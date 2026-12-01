from dataclasses import dataclass, asdict
from app.models.pokemon_model import BattlePokemon
from app.models.move_model import Move
from app.util.battle_util import calc_fastest, calc_damage
import random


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
    def to_dict(self):
        return {
            "trainer": self.name,
            "pokemon": self.pkm.to_dict()
        }


@dataclass
class _Turn:
    number: int
    attacker: int
    move: str
    hit: bool | None
    damage: int
    # Del defensor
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
        
    def to_dict(self):
        return asdict(self)


@dataclass
class Battle:
    participants: list[_Participants]
    turns: list[_Turn]
    winner: int | None = None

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
    def to_dict(self):
        return {
            "participants": [
                participant.to_dict()
                for participant in self.participants
            ],
            "turns": [
                turn.to_dict()
                for turn in self.turns
            ],
            "winner": self.winner
        }
        
    def current_hp(self, pkm_id : int = 0):
        if pkm_id in (0, 1):
            return next(
                (turn.remaining_hp for turn in reversed(self.turns) if turn.attacker == (1 - pkm_id)),
                self.participants[pkm_id].pkm.max_hp
            )
        else:
            return None
        
    def is_over(self):
        if self.current_hp(0) == 0:
            return (1,True)
        elif self.current_hp(1) == 0:
            return (0,True)

        return (None, False)

    def log(self):
        battle_info = [
            {
                "name": info.name,
                "pkm": info.pkm.name
            }
            for info in self.participants
        ]
        output = [f'{battle_info[0].get('name')} y  {battle_info[0].get('pkm')} VS {battle_info[1].get('name')} y  {battle_info[1].get('pkm')}']
        for turn in self.turns:
            match turn.hit:
                case True:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} usó {turn.move} causando {turn.damage} pts de daño.')
                case False:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} usó {turn.move} pero el ataque ha fallado.')
                case None:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} no puede usar {turn.move}.')
        return output

    def attack(self, move_name: str):
    
        bpkm0 = self.participants[0].pkm
        bpkm1 = self.participants[1].pkm

        fastest = calc_fastest(bpkm0, bpkm1)

        order = [0, 1] if fastest == 0 else [1, 0]

        for attacker_id in order:

            if self.is_over()[1]:
                return "over"
            
            attacker = self.participants[attacker_id].pkm
            defender = self.participants[1 - attacker_id].pkm
            def_hp = self.current_hp(1 - attacker_id)

            move = move_name if attacker_id == 0 else random.choice(self.participants[attacker_id].pkm.moves).name
            move = attacker.valid_move(move) 

            if not move:
                turn = (move.name, None, 0, def_hp)
            else:
                dmg = calc_damage(move, defender.types, def_hp)
                hp = def_hp - dmg[0] if dmg[0] <= def_hp else 0 
                turn = (move.name, dmg[1], dmg[0], hp)

            self.turns.append(
                _Turn(
                    number=self.turns[-1].number + 1 if self.turns else 1,
                    attacker=attacker_id,
                    move=turn[0],
                    hit=turn[1],
                    damage=turn[2],
                    remaining_hp=turn[3]
                )
            )

            over = self.is_over()
            if over[1]:
                self.winner = over[0]
