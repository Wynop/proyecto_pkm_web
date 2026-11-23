from dataclasses import dataclass, asdict
from app.models.pokemon_model import BattlePokemon
from app.util.battle_util import calc_damage, calc_fastest
import random
from pathlib import Path
from datetime import datetime
import json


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
    winner: str | None = None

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
        
    def is_over(self):
        if self.participants[0].pkm.current_hp == 0:
            return (1,True)
        elif self.participants[1].pkm.current_hp == 0:
            return (0,True)

        return (None, False)
    
    def current_hp(self, participant : int = 0):
        if participant in (0, 1):
            return self.participants[participant].pkm.current_hp
        else:
            return None
    
    def attack(self, move_name: str):
        bpkm0 = self.participants[0].pkm
        bpkm1 = self.participants[1].pkm

        fastest = calc_fastest(bpkm0, bpkm1)

        order = [0, 1] if fastest == 0 else [1, 0]

        for attacker_id in order:
            attacker = self.participants[attacker_id].pkm
            defender = self.participants[1 - attacker_id].pkm

            move = move_name if attacker_id == 0 else random.choice(self.participants[attacker_id].pkm.move_set).name

            turn = attacker.attack_to(defender, move)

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
                return self
    
        return self
        
    def log(self):
        battle_info = [
            {
                "name": info.name,
                "pkm": info.pkm.pkm.name
            }
            for info in self.participants
        ]
        output = [f'{battle_info[0].get('name')} y  {battle_info[0].get('pkm')} VS {battle_info[0].get('name')} y  {battle_info[0].get('pkm')}']
        for turn in self.turns:
            match turn.hit:
                case True:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} usó {turn.move} causando {turn.damage} pts de daño.')
                case False:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} usó {turn.move} pero el ataque ha fallado.')
                case None:
                    output.append(f'Turno {turn.number}: {battle_info[turn.attacker].get('pkm')} no puede usar {turn.move}.')
        return output
    
    def save(self):
        path = Path(__file__).resolve().parents[2] / "data" / "logs"
        path.mkdir(parents=True, exist_ok=True)

        trainer = self.participants[0].name
        pokemon = self.participants[0].pkm.pkm.name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        file_path = path / f"{timestamp}_{trainer}_{pokemon}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(self.to_dict(), file, indent=4, ensure_ascii=False)

        print("Guardado en:", file_path)
        return file_path

    
