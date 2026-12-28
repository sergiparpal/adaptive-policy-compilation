"""
§13 of `PLAN_MODEL_DRIFT.md`: what the model reads. How a rule, a ticket and a
decision are written, and how what the model writes is read back, is
`model_edit/texts.py`'s, called. Nothing here calls the model.

**One text serves the three groups.** It says that the list may have been
miscopied, that the policy may have changed since, and that the reviewer may
misread a rule, and nothing here can say which holds. What is new beside the
closed plan's text: how long ago each ticket came, what is forgotten, how a rule
is taken out, and, for `logged` alone, how many decisions of each rule nobody
complained about.

**The system prompt is that plan's where §13 leaves it as it was**, cut from its
own text between marks that must each be there once. `MD-g2` holds the whole to
§13, character for character.
"""

from __future__ import annotations

import json
from typing import Any, Iterable, Sequence

from edit.lists import Box, Decided, Rules
from harness.domain import ACTIONS, DOMAINS
from model_edit import texts as T
from model_edit.texts import Mask

NAMES = T.BLANK                    # every group is shown COLA_1 to COLA_8
Heard = tuple[int, Box, str]       # the arrival a notice came at, its ticket, its queue


def _between(text: str, start: str, end: str) -> str:
    """The stretch of a closed text from one mark up to another."""
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"not once in the closed text: {start!r} or {end!r}")
    return text[text.index(start):text.index(end)]


def _instead(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"not once in the closed text: {old!r}")
    return text.replace(old, new)


OPENING = """Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base tendria que decidir como la politica vigente de la empresa, y puede que
no lo haga: pudo copiarse mal, y la politica puede haber cambiado despues. La
politica no la tienes delante. Las diferencias que puede haber son estas:

  - falta una regla, o sobra;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo.

La mayoria de las reglas estan bien.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Habla por la politica vigente cuando llego el ticket, y puede que lea mal alguna
regla. Solo ve una parte: que nadie avise de un ticket no quiere decir que este
bien decidido.

Cada ticket lleva delante, entre parentesis, cuantos tickets hace que llego. Los
avisos se olvidan a los 500 tickets, y lo que se cambio por ellos se queda en la
base.
"""

SILENCE_SHOWN = """
Cada regla lleva detras, entre corchetes, cuantos de los ultimos 500 tickets
decidio sin que nadie avisara. Es un indicio de que acerto en ellos, y no dice si
la politica ha cambiado despues.
"""

# From the task to the check, `model_edit/texts.py`'s, but for how a rule goes out.
TASK = _instead(
    _between(T.SYSTEM, "\nTu tarea: escribir", "El motor prueba tus cambios"),
    """Los
identificadores son los de la base que se te muestra. Si un cambio sustituye a
una regla, su identificador pasa a nombrar a la nueva en los cambios siguientes.
""",
    """Para
quitarla, escribe null en "rule" y su identificador en "replaces". Los
identificadores son los de la base que se te muestra. Si un cambio sustituye a
una regla, su identificador pasa a nombrar a la nueva en los cambios siguientes;
si la quita, deja de valer.
""")

CHECK = """El motor prueba tus cambios uno a uno, en el orden en que los escribes. Aplica un
cambio solo si gracias a ese cambio algun ticket de los avisos que ves pasa a ir
a su cola, y ninguno que ya iba a la suya deja de ir. Si no, lo descarta.
"""

SILENCE_CHECKED = """\
Tambien lo descarta si cambia demasiadas decisiones de las que nadie aviso, entre
los ultimos 500 tickets: mas de tres por cada aviso que arregla, o mas de una si
el ticket de ese aviso estaba sin decidir.
"""

ANSWER = T.SYSTEM[T.SYSTEM.index("\nResponde UNICAMENTE"):]

# Why the log refused a change: the silent decisions it alters, less those it gives
# back, and the notices it puts right.
SILENTLY = "cambia {} decisiones de las que nadie aviso, y arregla {}"


def system(names: dict[str, str], logged: bool) -> str:
    text = (OPENING + (SILENCE_SHOWN if logged else "") + TASK + CHECK
            + (SILENCE_CHECKED if logged else "") + ANSWER)
    return text.format(domains=json.dumps(DOMAINS),
                       queues=json.dumps([names[q] for q in ACTIONS]))


# ---------------------------------------------------------------------------
# The lines a run fills
# ---------------------------------------------------------------------------

def rule_line(place: int, text: str, silent: int | None) -> str:
    """A rule and, in `logged`, its silent decisions."""
    return T.rule_line(place, text) + ("" if silent is None else f" [{silent}]")


def aged(ago: int, line: str) -> str:
    """A ticket's line with how many arrivals ago it came before it."""
    return f"  (hace {ago}) {line.lstrip()}"


def listed(rules: Rules, names: dict[str, str], silent: Sequence[int] | None) -> list[str]:
    counts: Sequence[int | None] = [None] * len(rules) if silent is None else silent
    return [T.LISTED] + [rule_line(i, T.written(r, names), n)
                         for i, (r, n) in enumerate(zip(rules, counts))]


def noticed(d: Decided, mask: Mask, new: Iterable[Heard], names: dict[str, str],
            now: int) -> list[str]:
    return [aged(now - j, T.notice_line(T.ticket(t), T.what_it_decides(d, mask(t), names),
                                        names[q])) for j, t, q in new]


# ---------------------------------------------------------------------------
# The two user messages
# ---------------------------------------------------------------------------

def first(rules: Rules, d: Decided, mask: Mask, old: Sequence[Heard], new: Iterable[Heard],
          names: dict[str, str], now: int, silent: Sequence[int] | None) -> str:
    """The first message of an ask: the list, the tickets of earlier notices while
    any is remembered, and the new notices. `now` is the arrival it is asked at."""
    out = listed(rules, names, silent)
    if old:
        out += ["", T.EARLIER] + [aged(now - j, T.kept_line(T.ticket(t), names[q]))
                                  for j, t, q in old]
    out += ["", T.NEW, *noticed(d, mask, new, names, now), "", T.FIRST_CLOSE]
    return "\n".join(out)


def again(rules: Rules, d: Decided, mask: Mask, applied: Sequence[int],
          refused: Sequence[tuple[int, str]], new: Iterable[Heard], names: dict[str, str],
          now: int, silent: Sequence[int] | None) -> str:
    """The second message: what became of each change, the list as it now stands,
    and the notices it still decides wrongly."""
    out = [T.made(applied)]
    if refused:
        out += ["", T.REFUSED] + [T.refused_line(n, w) for n, w in refused]
    out += ["", *listed(rules, names, silent), "", T.STILL,
            *noticed(d, mask, new, names, now), "", T.AGAIN_CLOSE]
    return "\n".join(out)


def takes_out(raw: Any) -> bool:
    """Whether a change, as the model wrote it, asks for a rule to be taken out."""
    return isinstance(raw, dict) and "rule" in raw and raw["rule"] is None

