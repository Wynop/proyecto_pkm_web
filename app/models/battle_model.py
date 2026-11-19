from dataclasses import dataclass
from app.models.pokemon_model import BattlePokemon
from app.util.battle_util import calc_damage, calc_fastest


@dataclass
class _Participants:
    name: str
    pkm: BattlePokemon

    @classmethod
    def from_dict(cls, part: dict):
        return cls(
            name=part["trainer"],
            pkm=BattlePokemon.from_dict(part["pokemon"]),
        )


@dataclass
class _Turn:
    number: int
    attacker: int
    move: str
    hit: bool
    damage: int
    remaining_hp: int

    @classmethod
    def from_dict(cls, turn: dict):
        return cls(
            number=turn["number"],
            attacker=turn["attacker"],
            move=turn["move"],
            hit=turn["hit"],
            damage=turn["damage"],
            remaining_hp=turn["remaining_hp"],
        )


@dataclass
class Battle:
    participants: list[_Participants]
    turns: list[_Turn]
    winner: str | None = None

    @classmethod
    def attack(cls, move_name):
        move = cls.participants[0].pkm.pkm.valid_move(move_name)
        if not move[1]:
            return (f'${cls.participants[0].pkm.name} no sabe como usar ${move_name}.', False)

        if calc_fastest(cls.participants[0].pkm, cls.participants[1].pkm) == 0:
            damage = calc_damage(move[0], )
            

    @classmethod
    def is_over(cls):
        if cls.participants[0].pkm.current_hp == 0:
            return (0,True)
        elif cls.participants[1].pkm.current_hp == 0:
            return (1,True)

        return (None, False)


    @classmethod
    def from_dict(cls, btt: dict):
        return cls(
            participants=[
                _Participants.from_dict(p)
                for p in btt["participants"]
            ],
            turns=[
                _Turn.from_dict(t)
                for t in btt.get("turns", [])
            ],
            winner=btt.get("winner")
        )

    
