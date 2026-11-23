from dataclasses import dataclass, asdict

@dataclass
class Move:
    name: str
    url: str
    accuracy: int | None
    power: int | None
    type: str

    def to_dict(self):
        return asdict(self)