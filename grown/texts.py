"""
§13 of `PLAN_GROWN.md`: what the model reads. Its two messages are
`model_drift/texts.py`'s for `logged`, called, and so is how a rule, a ticket, a
count and a decision are written, and how what the model writes is read back.
Nothing here calls the model.

**One text serves both groups.** It says that the list may have been miscopied or
written rule by rule from single tickets, and nothing here can say which holds.
What is new beside the closed plan's text: the last of the ways a list can differ,
that a rule does not beat those inside it wherever it stands, a reviewer who is
never wrong, and a change that takes the place of several rules.

**The system prompt is the closed one where §13 leaves it as it was**, cut from its
own text between marks that must each be there once. `GL-g2` holds the whole to
§13, character for character.
"""

from __future__ import annotations

import json

from harness.domain import ACTIONS, DOMAINS
from model_drift import texts as MX
from model_edit import texts as T

NAMES = T.REAL                     # §2.7: the queues' own names, in both groups

OPENING = """Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base tendria que decidir como la politica de la empresa, y no lo hace del
todo: pudo copiarse mal, o escribirse regla a regla a partir de tickets sueltos.
La politica no la tienes delante. Las diferencias que puede haber son estas:

  - falta una regla, o sobra;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo;
  - varias reglas se reparten lo que la politica dice con una sola, y unas
    aciertan y otras no.

La mayoria de las reglas acierta mas veces de las que falla, y hay reglas que
fallan solo en parte de lo que deciden.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Nunca se equivoca, pero solo ve una parte: que nadie avise de un ticket no quiere
decir que este bien decidido.

Cada ticket lleva delante, entre parentesis, cuantos tickets hace que llego. Los
avisos se olvidan a los 500 tickets, y lo que se cambio por ellos se queda en la
base.

Cada regla lleva detras, entre corchetes, cuantos de los ultimos 500 tickets
decidio sin que nadie avisara. Es un indicio de que acerto en ellos, y no una
prueba.
"""

INSIDE = """
Por el nivel 1, una regla no gana a las que quedan contenidas en ella, este donde
este. Si esas fallan, el cambio tiene que sustituirlas.
"""

# From the task to how a change is written, the closed text's, and one paragraph.
_UNDECIDED = "\nUn ticket que no casa ninguna regla queda sin decidir."
TASK = MX._instead(MX._between(MX.TASK, "\nTu tarea: escribir", "\nCOMO SE ESCRIBE UN CAMBIO"),
                   _UNDECIDED, INSIDE + _UNDECIDED)

CHANGE = """
COMO SE ESCRIBE UN CAMBIO

Cada cambio escribe una regla entera y dice que puesto ocupa:

  - "replaces": la lista de los identificadores de las reglas a las que
    sustituye, una o varias. Vacia, si la regla es nueva.
  - "before": el identificador de la regla justo encima de la cual se pone, o
    null. Con null, la regla se queda en el puesto de la primera de las que
    sustituye, y si es nueva va al final de la lista.

Cuando varias reglas fallan por lo mismo, un solo cambio puede ocupar el lugar de
todas. Para mover una regla, sustituyela por ella misma y di encima de cual va.
Para quitar reglas, escribe null en "rule" y sus identificadores en "replaces".
Los identificadores son los de la base que se te muestra. Si un cambio sustituye
reglas, el identificador de la primera pasa a nombrar a la nueva en los cambios
siguientes. Los de las demas, y los de las que se quitan, dejan de valer.

Una regla que fija los ocho atributos es un parche de un aviso anterior, para un
solo ticket. Puedes sustituirla si encuentras el error que hay detras.

"""

ANSWER = MX._instead(MX.ANSWER, '"replaces": "<identificador, o null>"',
                     '"replaces": ["<identificador>", ...]')


def system() -> str:
    text = OPENING + TASK + CHANGE + MX.CHECK + MX.SILENCE_CHECKED + ANSWER
    return text.format(domains=json.dumps(DOMAINS),
                       queues=json.dumps([NAMES[q] for q in ACTIONS]))
