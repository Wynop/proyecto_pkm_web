from dataclasses import dataclass
from app.models.move_model import Move
from app.models.pokemon_model import Pokemon


@dataclass
class _Participants:
    name: str
    pkm: Pokemon

    @classmethod
    def from_dict(self, part: dict):
        return self(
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
    def from_dict(self, turn: dict):
        return self(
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
    winner: str | None

    @classmethod
    def from_dict(self, btt: dict):
        return self(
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
