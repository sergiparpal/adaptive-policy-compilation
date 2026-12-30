"""
§13 of `PLAN_REWRITE.md`: what the model reads. One system prompt and one layout
serve both arms.

The rules of the engine, the attributes, the queues and the operators are
`model_drift/texts.py`'s, called; the lines of a rule and of a ticket are
`model_edit/texts.py`'s. The opening, the task, the shape of the answer and the two
titles are this plan's. `RW-g2` holds the whole to §13, character for character.

This module is on the model's path, and names no truth (§5, rule D).
"""

from __future__ import annotations

import json
from typing import Callable, Iterable, Sequence

from edit.lists import Box, Decided, Rules, queue_at
from harness.domain import ACTIONS, DOMAINS
from model_drift import texts as MX
from model_edit import texts as T

NAMES = T.REAL                     # the queues' own names

OPENING = """Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base tendria que decidir como la politica de la empresa, y no lo hace del
todo: se escribio regla a regla a partir de tickets sueltos, y puede que despues
se haya corregido aviso a aviso. La politica no la tienes delante. Las
diferencias que puede haber son estas:

  - falta una regla, o sobra;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo;
  - varias reglas se reparten lo que la politica dice con una sola, y unas
    aciertan y otras no.

La mayoria de las reglas acierta mas veces de las que falla, y hay reglas que
fallan solo en parte de lo que deciden.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Nunca se equivoca, pero solo ve una parte: avisa de cada ticket que queda sin
decidir, y de mas o menos la mitad de los que van a una cola que no es la suya.
Que nadie avise de un ticket no quiere decir que este bien decidido.

Cada regla lleva detras, entre corchetes, cuantos de los tickets que han llegado
decidio sin que nadie avisara. Es un indicio de que acerto en ellos, y no una
prueba.

"""

TASK = """Tu tarea: escribir la base otra vez, ENTERA, para que decida como la politica en
los tickets de los avisos, en los que se les parecen y en los que aun no han
llegado. Tu base sustituye a la actual: lo que no escribas se pierde. Puedes
conservar las reglas que esten bien. Donde varias reglas digan lo mismo a trozos,
busca la regla que hay detras y escribela una vez, con sus excepciones. Una regla
demasiado estrecha deja tickets a otra regla, o sin decidir. Una demasiado amplia
estropea decisiones que estaban bien.

"""

LEVELS = MX._between(MX.TASK, "COMO APLICA EL MOTOR LA BASE",
                     "Un ticket que no casa ninguna regla")

NESTED = """Por el nivel 1, una regla no gana a las que quedan contenidas en ella, este donde
este.

"""

DOMAIN = MX._between(MX.TASK, "Un ticket que no casa ninguna regla",
                     "COMO SE ESCRIBE UN CAMBIO")

ANSWER = """Una regla que fija los ocho atributos es un parche de un aviso, para un solo
ticket.

Responde UNICAMENTE con un objeto JSON, sin markdown, sin preambulo:

{
  "rules": [
    {"conditions": [{"attr": "...", "op": "...", "value": ...}],
     "action": "<cola>"}
  ]
}

Las reglas van en el orden en que el motor debe aplicar el nivel 2."""

SYSTEM = OPENING + TASK + LEVELS + NESTED + DOMAIN + ANSWER

DISPUTED = "AVISOS DEL REVISOR, de tickets que la base decide mal:"
SETTLED = "AVISOS DEL REVISOR, de tickets que la base ya manda a su cola:"
CLOSE = "Escribe la base entera."


def system(names: dict[str, str] = NAMES) -> str:
    return SYSTEM.replace("{domains}", json.dumps(DOMAINS)).replace(
        "{queues}", json.dumps([names[q] for q in ACTIONS]))


def message(rules: Rules, d: Decided, mask: Callable[[Box], int],
            told: Iterable[tuple[Box, str]], silent: Sequence[int],
            names: dict[str, str] = NAMES) -> str:
    """The list with each rule's silent decisions, and the noticed tickets, those
    it still sends elsewhere apart from those it already sends where they go. A
    section with no ticket is left out, title and all."""
    told = tuple(told)
    settled = [(t, q) for t, q in told if queue_at(d, mask(t)) == q]
    disputed = [(t, q) for t, q in told if queue_at(d, mask(t)) != q]
    out = MX.listed(rules, names, silent)
    if disputed:
        out += ["", DISPUTED, *T.noticed(d, mask, disputed, names)]
    if settled:
        out += ["", SETTLED, *(T.kept_line(T.ticket(t), names[q]) for t, q in settled)]
    return "\n".join([*out, "", CLOSE])


def messages(user: str) -> list[dict[str, str]]:
    return T.messages(system(), user)
