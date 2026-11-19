from app.models.pokemon_model import BattlePokemon
from app.config.constants import TYPE_EFFECTIVENESS
from app.models.move_model import Move
import random


def calc_effectiveness( atk_type: str, def_types: list[str]):
    output = 1.0
    
    for type in def_types:
        output = output * TYPE_EFFECTIVENESS[atk_type].get(type, 1.0)
        
    return output

def can_hit(acc: int | None) -> bool:
    if acc is None:
        return True
    return random.random() * 100 < acc

def calc_damage(move: Move, deffender : BattlePokemon):
    
    if not can_hit(move.accuracy):
        return (f'${move.name} ha fallado.', False)
    
    output = int(move.power / 10 + deffender.current_hp * random.uniform(0.15, 0.30))
    
    return (output, True)

def calc_fastest(pkm0 : BattlePokemon, pkm1 : BattlePokemon):
    if pkm0.pkm.stats.get('speed') > pkm1.pkm.stats.get('speed'):
        return 0
    else:
        return 1