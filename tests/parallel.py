"""
The whole suite, split across processes: what the hook and CI run.

    python3 -m tests.parallel             # as many processes as CPUs, up to 8
    python3 -m tests.parallel -j 4 -v     # four, and a line per finished module

It runs the tests `python3 -m unittest discover` finds, which goes on working and
is the way to run them in one process.

WHY. On 2026-12-28 the suite was one process on runners with four CPUs, and its
slowest job of the day took 15 minutes against a cap of 20.

HOW. This process finds and imports every test once, and forks. Each child takes
whole modules, one at a time, and runs them with `unittest`. A module is never
split, so `setUpClass`, `setUpModule` and what they build work as they do in one
process, and a table one module leaves cached still serves the next one its child
takes. One process per module would rebuild those tables 180 times, and cost more
CPU than it saves.

WHAT IT REFUSES TO CALL GREEN. A split suite has two ways to lose tests that one
process does not have, and both fail here:

  * **a child that dies**, killed or gone through `os._exit`, takes its module
    with it. The module is named, and the others go on;
  * **a test that never started.** Every test found is counted as it starts, and
    one that did not is a failure even if nothing else is.

It needs `fork`, so Linux or macOS. Elsewhere, `python3 -m unittest discover`.
"""

from __future__ import annotations

import argparse
import multiprocessing
import os
import sys
import time
import traceback
import unittest
import warnings
from multiprocessing.connection import wait
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# More than eight gain little: the longest module alone is most of what is left,
# and each process holds its own tables.
MOST = 8

# The slowest modules, slowest first, as timed on 2026-12-28. They are taken
# before the rest so that none is left running alone at the end. It is only about
# speed: a slow module missing here is run all the same, later. `-v` prints the
# times this list comes from.
FIRST = (
    "tests.test_family_register",
    "tests.test_students",
    "tests.test_ranking",
    "tests.test_model_drift",
    "tests.test_ranked",
    "tests.test_drift",
    "tests.test_pair_benchmark",
    "tests.test_order_determinism",
    "tests.test_default_rule_control",
    "tests.test_bound",
    "tests.test_model_edit",
    "tests.test_grown",
    "tests.test_rewrite",
    "tests.test_reviewer",
    "tests.test_selfcheck",
    "tests.test_family",
)


def cpus() -> int:
    """The CPUs this process may use, which a container or `taskset` can cut."""
    try:
        return len(os.sched_getaffinity(0))
    except AttributeError:
        return os.cpu_count() or 1


def leaves(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from leaves(test)
        else:
            yield test


def by_module(suite) -> dict[str, list]:
    """The tests of each module, in the order they were found. A module that
    could not be imported is a test of `unittest.loader`, and fails there."""
    groups: dict[str, list] = {}
    for test in leaves(suite):
        groups.setdefault(type(test).__module__, []).append(test)
    first = {name: i for i, name in enumerate(FIRST)}
    return {name: groups[name]
            for name in sorted(groups, key=lambda m: (first.get(m, len(first)), m))}


class _Result(unittest.TestResult):
    """`unittest`'s result, that also keeps which tests started."""

    def __init__(self) -> None:
        super().__init__()
        self.started: set[int] = set()

    def startTest(self, test) -> None:
        super().startTest(test)
        self.started.add(id(test))


def _whole(test) -> bool:
    """False for what `unittest` reports in the name of a class or a module whose
    set-up failed or was skipped."""
    return isinstance(test, unittest.TestCase)


def run_module(tests: list) -> dict:
    """One module's tests, and what the parent needs to know of them."""
    result = _Result()
    begun = time.perf_counter()
    # The suite drops each test as it finishes it, so the list is copied.
    unittest.TestSuite(list(tests)).run(result)
    never = [t for t in tests if id(t) not in result.started]
    # A set-up that failed or was skipped accounts for the tests behind it.
    accounted = any(not _whole(t) for t, _ in result.errors + result.skipped)
    bad = [("ERROR", str(t), text) for t, text in result.errors]
    bad += [("FAIL", str(t), text) for t, text in result.failures]
    bad += [("UNEXPECTED SUCCESS", str(t), "") for t in result.unexpectedSuccesses]
    if never and not accounted:
        bad += [("NEVER STARTED", str(t), "") for t in never]
    return {
        "ran": len(result.started),
        "skipped": len(result.skipped),
        "expected_failures": len(result.expectedFailures),
        "bad": bad,
        "seconds": time.perf_counter() - begun,
    }


def _child(groups, names, following, pipe) -> None:
    if not sys.warnoptions:
        warnings.simplefilter("default")  # as `python3 -m unittest` does
    while True:
        with following.get_lock():
            i = following.value
            following.value += 1
        if i >= len(names):
            break
        pipe.send((names[i], None))
        try:
            report = run_module(groups[names[i]])
        except Exception:  # `unittest` itself, not a test: say which module
            report = {"ran": 0, "skipped": 0, "expected_failures": 0, "seconds": 0.0,
                      "bad": [("ERROR", names[i], traceback.format_exc())]}
        pipe.send((names[i], report))
    pipe.close()


def run(suite, jobs: int, verbose: bool = False, out=None) -> bool:
    """Every test of the suite, across `jobs` processes. True if all is well."""
    out = out or sys.stderr
    begun = time.perf_counter()
    groups = by_module(suite)
    names = list(groups)
    found = sum(map(len, groups.values()))

    context = multiprocessing.get_context("fork")
    following = context.Value("i", 0)
    sys.stdout.flush()
    sys.stderr.flush()
    children, running = {}, {}
    jobs = max(1, min(jobs, len(names)))
    for _ in range(jobs):
        mine, theirs = context.Pipe(duplex=False)
        child = context.Process(target=_child, args=(groups, names, following, theirs))
        child.start()
        theirs.close()
        children[mine] = child

    reports: dict[str, dict] = {}
    try:
        while children:
            # A dead child closes its pipe, unless a process it had started still
            # holds it open. So the children are looked at too, once a second.
            for pipe in (wait(list(children), timeout=1)
                         or [p for p, c in children.items()
                             if c.exitcode is not None and not p.poll()]):
                try:
                    if children[pipe].exitcode is not None and not pipe.poll():
                        raise EOFError
                    name, report = pipe.recv()
                except (EOFError, OSError):
                    child = children.pop(pipe)
                    child.join()
                    pipe.close()
                    if pipe in running:
                        name = running.pop(pipe)
                        reports[name] = {
                            "ran": 0, "skipped": 0, "expected_failures": 0,
                            "seconds": 0.0,
                            "bad": [("CHILD DIED", name,
                                     f"exit code {child.exitcode}; none of its "
                                     f"{len(groups[name])} tests is counted\n")]}
                    continue
                if report is None:
                    running[pipe] = name
                    continue
                running.pop(pipe, None)
                reports[name] = report
                if verbose:
                    print(f"{report['seconds']:7.1f} s  {report['ran']:4d} tests  {name}"
                          + ("  FAILED" if report["bad"] else ""), file=out, flush=True)
    finally:
        for child in children.values():
            child.terminate()

    bad = [entry for name in names if name in reports for entry in reports[name]["bad"]]
    # Only when every child has died are there modules nobody took.
    bad += [("NEVER STARTED", name, f"its {len(groups[name])} tests\n")
            for name in names if name not in reports]
    for kind, which, text in bad:
        print("=" * 70, f"{kind}: {which}", "-" * 70, text, sep="\n", file=out)

    ran, skipped, expected = (sum(r[key] for r in reports.values())
                              for key in ("ran", "skipped", "expected_failures"))
    print("-" * 70, file=out)
    print(f"Ran {ran} tests of {found} in {time.perf_counter() - begun:.1f}s, "
          f"{len(names)} modules, {jobs} processes\n", file=out)
    details = [f"{label}={n}" for label, n in
               (("problems", len(bad)), ("skipped", skipped),
                ("expected failures", expected)) if n]
    print(("FAILED" if bad else "OK") + (f" ({', '.join(details)})" if details else ""),
          file=out, flush=True)
    return not bad


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python3 -m tests.parallel",
                                     description="The suite, split across processes.")
    parser.add_argument("-j", "--jobs", type=int, default=min(MOST, cpus()),
                        help="processes (by default, the CPUs, up to %(default)s here)")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="a line per finished module, with its time")
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error("-j takes 1 or more")
    if "fork" not in multiprocessing.get_all_start_methods():
        parser.error("this system has no fork: run python3 -m unittest discover")
    begun = time.perf_counter()
    suite = unittest.defaultTestLoader.discover(str(REPO))
    print(f"{suite.countTestCases()} tests found in {time.perf_counter() - begun:.1f}s",
          file=sys.stderr, flush=True)
    return 0 if run(suite, args.jobs, args.verbose) else 1


if __name__ == "__main__":
    sys.exit(main())
