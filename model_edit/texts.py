"""
§13 of `PLAN_MODEL_EDIT.md`: what the model reads, and how what it writes is
read back. Nothing here calls the model, and nothing here reads a truth: the
queue a notice names reaches these texts only as an argument.

**A rule is written one way**, whatever way it came, with one condition for each
attribute it limits. An attribute with one value is `eq`; a run of severities
or of prior tickets that starts at the least value is `lte`, and one that ends
at the most is `gte`; any other set of values is `in`; a rule that limits
nothing is `severity gte 1`. So no rule is written with more than eight
conditions, which rung 2's validator would refuse. `ME-g2` reads every rule of
every base back through `read_rule`, the path the model's own rules take, and
holds it to the same region.

**A rule the model writes is read as a compile's is**, by rung 2's validator,
after its queue's shown name is turned back into the queue. A name it was not
shown is refused in the validator's own words, `accion invalida`, so a real
queue's name written where the model read `COLA_1` to `COLA_8` is refused like
any other. A rule whose region holds no ticket is refused too: no repair needs
one, and the list could not show it.
"""

from __future__ import annotations

import json
from typing import Any, Callable, Iterable, Sequence

from edit.lists import ORDERED, WHOLE, Box, Decided, Rule, Rules, box_of, case_of, queue_at
from harness.domain import ACTIONS, ATTRIBUTES, DOMAINS
from rung2.engine2 import RuleValidationError, validate_conditions

BLANK = {q: f"COLA_{i + 1}" for i, q in enumerate(ACTIONS)}
REAL = {q: q for q in ACTIONS}
NAMES = {"blank": BLANK, "real": REAL}

SYSTEM = """Eres el responsable de mantener la base de reglas de un sistema de triaje de
tickets. El motor simbolico decide con ella a que cola va cada ticket.

La base es una copia de la politica de la empresa, y la copia tiene errores. La
politica no la tienes delante. Los errores que puede haber son estos:

  - falta una regla;
  - una regla es demasiado estrecha, o demasiado amplia;
  - una regla nombra una cola que no es la suya;
  - una regla esta en un puesto que no es el suyo.

La mayoria de las reglas estan bien.

Un revisor avisa de decisiones equivocadas y dice a que cola debe ir el ticket.
Nunca se equivoca, pero solo ve una parte: que nadie avise de un ticket no quiere
decir que este bien decidido.

Tu tarea: escribir los cambios que la base necesita para decidir como la
politica, en los tickets de los avisos y en los que se les parecen. Un mismo
error suele estar detras de varios avisos: busca el error de la base, no solo la
forma de llevar un ticket a su cola. Un cambio demasiado estrecho deja el error
en los tickets parecidos. Uno demasiado amplio estropea decisiones que estaban
bien, y puede que nadie avise.

COMO APLICA EL MOTOR LA BASE

El motor aplica dos niveles:

  NIVEL 1, automatico: si el conjunto de casos que cubre una regla esta
  CONTENIDO en el de otra, la mas contenida gana. Las excepciones anidadas
  dentro de un caso general se ordenan solas.

  NIVEL 2, por el orden de la lista: cuando dos reglas se solapan sin que una
  contenga a la otra, gana la que aparece antes en la lista.

Un ticket que no casa ninguna regla queda sin decidir. Toda regla necesita al
menos una condicion: una regla por defecto lleva una que casan todos los tickets,
como severity gte 1.

ATRIBUTOS DISPONIBLES Y SUS DOMINIOS:
{domains}

severity: 1 = critica, 4 = baja.

COLAS:
{queues}

OPERADORES: eq, neq, lte, gte, in
  - lte y gte SOLO sobre severity y prior_tickets_30d
  - in requiere una lista de valores del dominio

COMO SE ESCRIBE UN CAMBIO

Cada cambio escribe una regla entera y dice que puesto ocupa:

  - "replaces": el identificador de la regla a la que sustituye, o null si la
    regla es nueva.
  - "before": el identificador de la regla justo encima de la cual se pone, o
    null. Con null, la regla se queda en el puesto de la que sustituye, y si es
    nueva va al final de la lista.

Para mover una regla, sustituyela por ella misma y di encima de cual va. Los
identificadores son los de la base que se te muestra. Si un cambio sustituye a
una regla, su identificador pasa a nombrar a la nueva en los cambios siguientes.

Una regla que fija los ocho atributos es un parche de un aviso anterior, para un
solo ticket. Puedes sustituirla si encuentras el error que hay detras.

El motor prueba tus cambios uno a uno, en el orden en que los escribes. Aplica un
cambio solo si gracias a ese cambio algun ticket de los avisos pasa a ir a su
cola, y ninguno que ya iba a la suya deja de ir. Si no, lo descarta.

Responde UNICAMENTE con un objeto JSON, sin markdown, sin preambulo:

{{
  "changes": [
    {{"rule": {{"conditions": [{{"attr": "...", "op": "...", "value": ...}}],
              "action": "<cola>"}},
     "replaces": "<identificador, o null>",
     "before": "<identificador, o null>",
     "note": "<una frase>"}}
  ]
}}"""

# The lines of the two user messages that no base, ticket or answer changes.
LISTED = "BASE ACTUAL, en el orden de la lista:"
EARLIER = "TICKETS DE AVISOS ANTERIORES, que la base ya manda a su cola:"
NEW = "AVISOS NUEVOS, de tickets que la base decide mal:"
FIRST_CLOSE = "Escribe los cambios que hagan falta, y ninguno mas."
NONE_MADE = "No se ha aplicado ninguno de tus cambios."
ONE_MADE = "Se ha aplicado el cambio {}."
SOME_MADE = "Se han aplicado los cambios {} y {}."
REFUSED = "Descartados:"
STILL = "AVISOS NUEVOS que la base sigue decidiendo mal:"
AGAIN_CLOSE = "Escribe otros cambios, con el mismo formato y los identificadores de esta base."
UNMATCHED = "queda sin decidir: no casa ninguna regla"
WENT = "va a {}, por {}"
CLASH = "queda sin decidir: chocan {}"

# Why a change was refused, by kind (§3). `breaks` names the ticket it took out
# of its queue, and that queue; `unknown` the identifier as the answer wrote it.
WHY = {"nothing": "no hace que ningun ticket de los avisos pase a ir a su cola",
       "breaks": "saca de su cola a un ticket de los avisos que ya iba bien:\n    {} -> {}",
       "unknown": "la base no tiene ninguna regla {}",
       "invalid": "la regla no es valida: {}"}
EMPTY = "la regla no casa ningun ticket"


def system(names: dict[str, str]) -> str:
    return SYSTEM.format(domains=json.dumps(DOMAINS),
                         queues=json.dumps([names[q] for q in ACTIONS]))


# ---------------------------------------------------------------------------
# A rule, a ticket and a notice, written for the model
# ---------------------------------------------------------------------------

def conditions(box: Box) -> list[tuple[str, str, Any]]:
    """A region in the DSL's words, one way and one condition an attribute: one
    value as `eq`, a run of an ordered attribute from its least value as `lte`
    and to its most as `gte`, any other set as `in`. So a rule is written with
    one condition an attribute, eight at most, which rung 2's validator takes;
    a run that reaches neither end is a set. A region that limits nothing is
    written with the one condition that holds everywhere."""
    out: list[tuple[str, str, Any]] = []
    for i, (a, b, w) in enumerate(zip(ATTRIBUTES, box, WHOLE)):
        if b == w:
            continue
        vs = [v for n, v in enumerate(DOMAINS[a]) if b >> n & 1]
        if len(vs) == 1:
            out.append((a, "eq", vs[0]))
        elif ORDERED[i] and b & 1 and b & (b + 1) == 0:              # from the least
            out.append((a, "lte", vs[-1]))
        elif ORDERED[i] and b == w & ~((b & -b) - 1):                  # to the most
            out.append((a, "gte", vs[0]))
        else:
            out.append((a, "in", vs))
    return out or [("severity", "gte", 1)]


def as_json(rule: Rule, names: dict[str, str]) -> dict[str, Any]:
    """A rule as the model writes one."""
    return {"conditions": [{"attr": a, "op": op, "value": v}
                           for a, op, v in conditions(rule.box)],
            "action": names[rule.queue]}


def written(rule: Rule, names: dict[str, str]) -> str:
    return ("SI " + " AND ".join(f"{a} {op} {json.dumps(v)}" for a, op, v in conditions(rule.box))
            + f" ENTONCES {names[rule.queue]}")


def identifier(place: int) -> str:
    """The identifier of the rule at `place`, counted from 0."""
    return f"R{place + 1:02d}"


def ticket(box: Box) -> str:
    return json.dumps(case_of(box).as_dict())


def rule_line(place: int, text: str) -> str:
    return f"  {identifier(place)}: {text}"


def kept_line(t: str, name: str) -> str:
    return f"  {t} -> {name}"


def notice_line(t: str, what: str, name: str) -> str:
    return f"  {t} {what}. Debe ir a {name}."


def joined(xs: Sequence[str]) -> str:
    """`1`, `1 y 2`, `1, 2 y 4`."""
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" y {xs[-1]}"


def what_it_decides(d: Decided, bit: int, names: dict[str, str]) -> str:
    """What the list decides at a ticket, and by which rule; or why it decides
    nothing there."""
    x = queue_at(d, bit)
    by = [identifier(i) for i, u in enumerate(d.unbeaten) if u & bit]
    if x is not None:
        return WENT.format(names[x], by[0])
    return CLASH.format(joined(by)) if by else UNMATCHED


def refused_line(n: int, why: str) -> str:
    return f"  - el cambio {n}: {why}."


def made(ns: Sequence[int]) -> str:
    if not ns:
        return NONE_MADE
    if len(ns) == 1:
        return ONE_MADE.format(ns[0])
    return SOME_MADE.format(", ".join(str(n) for n in ns[:-1]), ns[-1])


def why(kind: str, *what: Any) -> str:
    return WHY[kind].format(*what)


# ---------------------------------------------------------------------------
# The two user messages
# ---------------------------------------------------------------------------

Mask = Callable[[Box], int]


def listed(rules: Rules, names: dict[str, str]) -> list[str]:
    return [LISTED] + [rule_line(i, written(r, names)) for i, r in enumerate(rules)]


def noticed(d: Decided, mask: Mask, new: Iterable[tuple[Box, str]],
            names: dict[str, str]) -> list[str]:
    return [notice_line(ticket(t), what_it_decides(d, mask(t), names), names[q])
            for t, q in new]


def first(rules: Rules, d: Decided, mask: Mask, old: Iterable[tuple[Box, str]],
          new: Iterable[tuple[Box, str]], names: dict[str, str]) -> str:
    """The first message of an ask: the list, the tickets of earlier notices
    while there are any, and the new notices."""
    out = listed(rules, names)
    old = list(old)
    if old:
        out += ["", EARLIER] + [kept_line(ticket(t), names[q]) for t, q in old]
    out += ["", NEW, *noticed(d, mask, new, names), "", FIRST_CLOSE]
    return "\n".join(out)


def again(rules: Rules, d: Decided, mask: Mask, applied: Sequence[int],
          refused: Sequence[tuple[int, str]], new: Iterable[tuple[Box, str]],
          names: dict[str, str]) -> str:
    """The second message: what became of each change, the list as it now
    stands, and the notices it still decides wrongly."""
    out = [made(applied)]
    if refused:
        out += ["", REFUSED] + [refused_line(n, w) for n, w in refused]
    out += ["", *listed(rules, names), "", STILL, *noticed(d, mask, new, names),
            "", AGAIN_CLOSE]
    return "\n".join(out)


def messages(system_text: str, user: str) -> list[dict[str, str]]:
    return [{"role": "system", "content": system_text}, {"role": "user", "content": user}]


def turn(payload: Any) -> str:
    """The model's answer as the assistant's turn, keys in the order written,
    as `reasoned_loop.protocol.turn` writes it."""
    return json.dumps(payload, ensure_ascii=False)


# ---------------------------------------------------------------------------
# What the model writes, read back
# ---------------------------------------------------------------------------

class Invalid(Exception):
    """A rule the validator refuses, with its reason in the validator's words."""


def read_rule(raw: Any, names: dict[str, str]) -> Rule:
    """A rule as the model wrote it: its shown queue name turned back into the
    queue, then rung 2's validator, then its region."""
    raw = raw if isinstance(raw, dict) else {}
    action = raw.get("action")
    back = {v: k for k, v in names.items()}
    queue = back.get(action) if isinstance(action, str) else None
    if queue is None:
        raise Invalid(f"accion invalida: {action!r}")
    try:
        rule = validate_conditions({**raw, "action": queue}, case=None)
    except RuleValidationError as exc:
        raise Invalid(str(exc)) from exc
    box = box_of(rule.conditions)
    if not all(box):
        raise Invalid(EMPTY)
    return Rule(box, queue)
