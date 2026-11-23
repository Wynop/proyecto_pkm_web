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
            "hp": "Tanque",
            "attack": "Atacante físico",
            "defense": "Defensor físico",
            "special-attack": "Atacante especial",
            "special-defense": "Defensor especial",
            "speed": "Velocista"
        }

        stat_max = max(self.stats, key=self.stats.get)
        return categorias.get(stat_max, "Desconocido")

    @classmethod
    def from_dict(cls, pkm: dict) -> "Pokemon":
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

    def valid_move(self, input):
        for move in self.moves:
            if move.name == input:
                return (move, True)
        return (None, False)
    
class BattlePokemon:

    def __init__(self, pkm: Pokemon, move_set: list[Move] | None = None):
        self.pkm = pkm
        self.current_hp = pkm.stats.get("hp", 0)
        self.move_set = move_set

    @classmethod
    def from_dict(cls, data: dict) -> "BattlePokemon":
        pokemon = Pokemon.from_dict(data["pkm"])

        return cls(
            pkm=pokemon,
            current_hp=data["current_hp"],
            move_set=[
                Move(**move) for move in data["move_set"]
            ] if data.get("move_set") is not None else None
        )
    def to_dict(self):
        return {
            "pkm": self.pkm.to_dict(),
            "current_hp": self.current_hp,
            "move_set": (
                [move.to_dict() for move in self.move_set]
                if self.move_set is not None
                else None
            )
        }
    
    def attack_to(self, target: BattlePokemon, move_name: str | None = None ):
 
        
        move = self.pkm.valid_move(move_name) 
        if not move[1]:
            return ( move_name, None, 0, target.current_hp)
        else:
            move = move[0]
            
        dmg = calc_damage(move, target)
        
        if dmg[1]:
            target.get_damage(dmg[0])
            return (move_name, True, dmg[0], target.current_hp)
        else:
            return (move_name, False, 0, target.current_hp)
        
            
    def get_damage(self, damage):
        self.current_hp = self.current_hp - damage
        
        if self.current_hp < 0:
            self.current_hp = 0
    

        


    



    