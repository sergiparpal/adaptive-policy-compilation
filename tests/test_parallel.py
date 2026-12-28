"""
The runner that splits the suite, `tests/parallel.py`.

WHAT IS PINNED HERE, AND WHY. The hook and CI believe this runner, so what matters
is that it cannot say OK over a test that failed or that nobody ran. The suites
below are made up, a few lines each, and are run for real, across real processes:

  * a failure, an error, a set-up that fails and a module that cannot be imported
    are failures, and the text says which;
  * a child that dies is a failure, whether it goes through `os._exit`, is killed,
    or leaves behind a process of its own that keeps its pipe open;
  * a test that never starts is a failure, though nothing else is;
  * a skipped class, whose tests never start either, is not;
  * the modules a dead child leaves are run by the others.

And that no module is split and none is left out, whatever the order.
"""

import io
import multiprocessing
import os
import signal
import tempfile
import time
import unittest
from pathlib import Path

from tests import parallel


def made_up(module: str, **methods) -> unittest.TestSuite:
    """A suite of one class that says it lives in `module`."""
    case = type("Made", (unittest.TestCase,), {"__module__": module, **methods})
    return unittest.defaultTestLoader.loadTestsFromTestCase(case)


def passes(self):
    pass


def fails(self):
    self.assertEqual(1, 2)


@unittest.skipUnless("fork" in multiprocessing.get_all_start_methods(), "no fork here")
class TestTheRunner(unittest.TestCase):

    def run_it(self, *suites, jobs=2, verbose=False):
        out = io.StringIO()
        good = parallel.run(unittest.TestSuite(suites), jobs, verbose, out)
        return good, out.getvalue()

    def assertRefused(self, *suites, says, jobs=2):
        good, text = self.run_it(*suites, jobs=jobs)
        self.assertFalse(good, text)
        for part in says:
            self.assertIn(part, text)
        self.assertRegex(text, r"\nFAILED \(problems=\d+")
        return text

    def test_all_passing(self):
        good, text = self.run_it(*(made_up(f"m{i}", test_a=passes, test_b=passes)
                                   for i in range(5)))
        self.assertTrue(good, text)
        self.assertIn("Ran 10 tests of 10", text)
        self.assertTrue(text.endswith("\nOK\n"), text)

    def test_more_processes_than_modules(self):
        good, text = self.run_it(made_up("m", test_a=passes), jobs=6)
        self.assertTrue(good, text)

    def test_the_verbose_lines(self):
        _, text = self.run_it(made_up("one", test_a=passes), made_up("two", test_a=fails),
                              verbose=True)
        self.assertRegex(text, r"1 tests  one\n")
        self.assertRegex(text, r"1 tests  two  FAILED\n")

    def test_a_failure_and_an_error(self):
        def raises(self):
            raise ValueError("made up")
        self.assertRefused(made_up("m1", test_a=passes, test_b=fails),
                           made_up("m2", test_c=raises),
                           says=("FAIL: test_b", "1 != 2", "ERROR: test_c",
                                 "ValueError: made up", "Ran 3 tests of 3", "problems=2"))

    def test_an_unexpected_success(self):
        # A function of its own: the decorator marks the one it is given.
        self.assertRefused(made_up("m", test_a=unittest.expectedFailure(lambda self: None)),
                           says=("UNEXPECTED SUCCESS: test_a",))

    def test_an_expected_failure_is_no_problem(self):
        good, text = self.run_it(made_up("m", test_a=unittest.expectedFailure(
            lambda self: self.fail("made up"))))
        self.assertTrue(good, text)
        self.assertIn("OK (expected failures=1)", text)

    def test_a_set_up_that_fails(self):
        def boom(cls):
            raise RuntimeError("made up")
        self.assertRefused(made_up("m", setUpClass=classmethod(boom), test_a=passes),
                           says=("RuntimeError: made up", "Ran 0 tests of 1", "problems=1"))

    def test_a_skipped_class_is_no_problem(self):
        def skip(cls):
            raise unittest.SkipTest("made up")
        good, text = self.run_it(made_up("m1", setUpClass=classmethod(skip), test_a=passes),
                                 made_up("m2", test_a=passes))
        self.assertTrue(good, text)
        self.assertIn("Ran 1 tests of 2", text)
        self.assertIn("OK (skipped=1)", text)

    def test_a_module_that_cannot_be_imported(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "test_broken.py").write_text("import no_such_module_made_up\n")
            loaded = unittest.TestLoader().discover(folder, top_level_dir=folder)
        self.assertRefused(loaded, made_up("m", test_a=passes),
                           says=("no_such_module_made_up",))

    def test_a_test_that_never_starts(self):
        def lost(self, result=None):
            return result
        self.assertRefused(made_up("m1", test_a=passes), made_up("m2", run=lost, test_z=passes),
                           says=("NEVER STARTED: test_z", "Ran 1 tests of 2"))

    def test_a_child_that_leaves(self):
        """The others run every module it did not take."""
        text = self.assertRefused(
            made_up("m0", test_a=lambda self: os._exit(0)),
            *(made_up(f"m{i}", test_a=passes) for i in range(1, 9)),
            says=("CHILD DIED: m0", "exit code 0", "Ran 8 tests of 9", "problems=1"))
        self.assertNotIn("NEVER STARTED", text)

    def test_every_child_killed(self):
        def killed(self):
            os.kill(os.getpid(), signal.SIGKILL)
        self.assertRefused(*(made_up(f"m{i}", test_a=killed) for i in range(3)), jobs=2,
                           says=("CHILD DIED: m0", "CHILD DIED: m1", "exit code -9",
                                 "NEVER STARTED: m2", "Ran 0 tests of 3"))

    def test_a_child_that_dies_and_leaves_a_process_behind(self):
        """That process holds the child's pipe open, so its end never comes."""
        with tempfile.TemporaryDirectory() as folder:
            note = Path(folder) / "pid"

            def leaves_one(self):
                other = multiprocessing.get_context("fork").Process(target=time.sleep,
                                                                    args=(60,))
                other.start()
                note.write_text(str(other.pid))
                os._exit(3)

            self.assertRefused(made_up("m", test_a=leaves_one),
                               says=("CHILD DIED: m", "exit code 3"))
            pid = int(note.read_text())
            os.kill(pid, 0)      # still there: the runner did not wait for it
            os.kill(pid, signal.SIGKILL)

    def test_no_module_is_split_and_none_is_left_out(self):
        names = [f"m{i}" for i in range(6)] + [parallel.FIRST[1], parallel.FIRST[0]]
        suites = [made_up(name, test_a=passes, test_b=passes) for name in names]
        # The same module twice, apart, as a class imported from another would be.
        groups = parallel.by_module(unittest.TestSuite(suites + [made_up("m0", test_c=passes)]))
        self.assertEqual(list(groups)[:3], [parallel.FIRST[0], parallel.FIRST[1], "m0"])
        self.assertEqual({name: len(tests) for name, tests in groups.items()},
                         {**dict.fromkeys(names, 2), "m0": 3})


class TestTheList(unittest.TestCase):

    def test_the_modules_taken_first_exist(self):
        """A renamed module would only be taken later, in silence."""
        for name in parallel.FIRST:
            with self.subTest(name):
                self.assertTrue((parallel.REPO / (name.replace(".", "/") + ".py")).is_file())
        self.assertEqual(len(set(parallel.FIRST)), len(parallel.FIRST))


if __name__ == "__main__":
    unittest.main()
