import random
from app.models.pokemon_model import BattlePokemon

class BattleService:

    def __init__(self, pkm_service):
        self.pkm_service = pkm_service


    def battle_random(self, pkm):
        
        if not pkm:
            return ("You must enter a Pokémon name.", False)
        
        data = self.pkm_service.get_all_pkm()
        battle_data = []
        
        for item in data:
            if item.name.lower() == pkm:
                battle_data.append(
                    BattlePokemon(
                        pkm=item,
                        current_hp=item.stats["hp"],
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
                        current_hp=pkm_rand.stats["hp"],
                        move_set=random.sample(pkm_rand.moves, 4)
                    )
                )
                break
        
        return (battle_data, True)

    def attack(self, move):

        return None

    