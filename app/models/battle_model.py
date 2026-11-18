from dataclasses import dataclass
from app.models.pokemon_model import Pokemon


@dataclass
class _Participants:
    name: str
    pkm: Pokemon

    @classmethod
    def from_dict(cls, part: dict):
        return cls(
            name=part["trainer"],
            pkm=Pokemon.from_dict(part["pokemon"]),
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
        if not cls.participants[0].pkm.valid_move(move_name):
            return False
            

    @classmethod
    def is_over(cls):
        return True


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

    
