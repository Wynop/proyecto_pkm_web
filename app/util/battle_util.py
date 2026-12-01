from app.config.constants import TYPE_EFFECTIVENESS
from app.models.move_model import Move
import random


def calc_effectiveness(atk_type: str, def_types: list[str]):
    output = 1.0

    for type in def_types:
        output = output * TYPE_EFFECTIVENESS[atk_type].get(type, 1.0)

    return output


def can_hit(acc: int | None) -> bool:
    if acc is None:
        return True
    return random.random() * 100 < acc


def calc_fastest(pkm0, pkm1):
    if pkm0.stats.get("speed") >= pkm1.stats.get("speed"):
        return 0
    else:
        return 1


def calc_damage(move: Move, def_types: list[str], def_hp: int):
    if not can_hit(move.accuracy):
        return (0, False)

    output = int(
        (move.power * random.uniform(0.5, 0.15) + def_hp * random.uniform(0.15, 0.30))
        * calc_effectiveness(move.type, def_types)
    )

    return (output, True)
