from dataclasses import dataclass
from app.models.move_model import Move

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

    @classmethod
    def valid_move(cls, input):
        for move in cls.moves:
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


    



    