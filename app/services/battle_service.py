import random
from app.config.deps import PokemonService, ToJsonRepository
from app.models.pokemon_model import BattlePokemon, Pokemon
from app.models.battle_model import Battle

class BattleService:

    def __init__(self, pkm_service : PokemonService , json_repository : ToJsonRepository):
        self.pkm_service = pkm_service
        self.json_repository = json_repository 


    def battle_random(self, pkm : str):
        
        if not pkm:
            return ("You must enter a Pokémon name.", False)
        
        data : list[Pokemon] = self.pkm_service.get_all_pkm()
        battle_data = []
        
        for item in data:
            if item.name.lower() == pkm:
                battle_data.append(
                    BattlePokemon(
                        pkm=item,
                        move_set=random.sample(item.moves, 4)
                        ))
                break
        
        if len(battle_data) == 0:
            return ("That Pokémon does not exist.", False)
    
        while True:
            pkm_rand = random.choice(data)
        
            if pkm_rand.name != battle_data[0].name:
                battle_data.append(
                    BattlePokemon(
                        pkm=pkm_rand,
                        move_set=random.sample(pkm_rand.moves, 4)
                    )
                )
                break
        
        return (battle_data, True)

    def play_turn(self, battle: Battle, move_name : str):
        if battle.winner is None:
            battle.attack(move_name)
            return True
        else:
            return False

    def battle_tojson(self, battle: Battle):
        self.json_repository.save_battle_json(battle)
    