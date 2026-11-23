
from pathlib import Path
from datetime import datetime
import json

class ToJsonRepository:

    @staticmethod
    def save_battle_json(input):
        path = Path(__file__).resolve().parents[2] / "data" / "logs"
        path.mkdir(parents=True, exist_ok=True)

        trainer = input.participants[0].name
        pokemon = input.participants[0].pkm.pkm.name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        file_path = path / f"{timestamp}_{trainer}_{pokemon}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(input.to_dict(), file, indent=4, ensure_ascii=False)

        print("Guardado en:", file_path)
        return file_path