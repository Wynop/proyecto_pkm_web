from dataclasses import dataclass
from app.models.move_model import Move
from app.util.battle_util import calc_damage

@dataclass
class Pokemon:
    id: int
    name: str
    height: int
    weight: int
    types: list[str]
    stats: dict[str, int]
    sprites: list[str]
    moves: list[Move]
    
    @property
    def categoria(self) -> str:
        categorias = {
            "hp": "Tank",
            "attack": "Attacker",
            "defense": "Defender",
            "special-attack": "Attacker",
            "special-defense": "Defender",
            "speed": "Speedster"
        }

        stat_max = max(self.stats, key=self.stats.get)
        return categorias.get(stat_max, "Desconocido")

    @classmethod
    def from_dict(cls, pkm: dict):
        return cls(
            id=pkm["id"],
            name=pkm["name"],
            height=pkm["height"],
            weight=pkm["weight"],
            types=pkm["types"],
            stats={s["name"]: s["value"] for s in pkm["stats"]},
            sprites=list(pkm["sprites"].values()),
            moves=[Move(**m) for m in pkm["moves"]],
        )
        
    def to_dict(self):
        sprite_names = [
            "front_default",
            "back_default",
            "front_shiny",
            "back_shiny"
        ]

        return {
            "id": self.id,
            "name": self.name,
            "height": self.height,
            "weight": self.weight,
            "types": self.types,
            "stats": [
                {"name": name, "value": value}
                for name, value in self.stats.items()
            ],
            "sprites": dict(zip(sprite_names, self.sprites)),
            "moves": [move.to_dict() for move in self.moves]
        }
    
class BattlePokemon:

    def __init__(self, pkm: Pokemon, move_set: list[Move] | None = None):
        self.id = pkm.id
        self.name = pkm.name
        self.types = pkm.types
        self.stats = pkm.stats
        self.sprites = pkm.sprites
        self.moves = move_set
        self.max_hp = pkm.stats.get("hp", 0)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id = data["id"],
            name = data["name"],
            types = data["types"],
            stats = data["stats"],
            sprites=list(data["sprites"].values()),
            moves=[
                Move(**move) for move in data["moves"]
            ] if data.get("moves") is not None else None,
            max_hp=data["max_hp"]
        )
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "types": self.types,
            "stats": self.stats,
            "moves": (
                [move.to_dict() for move in self.moves]
                if self.moves is not None
                else None
            ),
            "max_hp": self.max_hp
        }

    def valid_move(self, input : str):
        for move in self.moves:
            if move.name == input:
                return move
        return None



    

        


    



    