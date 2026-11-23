import random
from app.services.pokemon_service import PokemonService
from app.models.pokemon_model import BattlePokemon, Pokemon
from app.models.battle_model import Battle

class BattleService:

    def __init__(self, pkm_service : PokemonService):
        self.pkm_service = pkm_service


    def battle_random(self, pkm):
        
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
        
            if pkm_rand.name != battle_data[0].pkm.name:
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
            return battle.attack(move_name)
        else:
            return battle
    