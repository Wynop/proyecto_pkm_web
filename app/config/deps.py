from app.repositories.pokemon_repository import PokemonRepository
from app.repositories.toJson_repository import ToJsonRepository
from app.services.pokemon_service import PokemonService
from app.services.battle_service import BattleService
from app.services.auth_services import AuthService

POKEMON_REPOSITORY = PokemonRepository()
TOJSON_REPOSITORY = ToJsonRepository()
POKEMON_SERVICE = PokemonService(POKEMON_REPOSITORY)
BATTLE_SERVICE = BattleService(POKEMON_SERVICE, TOJSON_REPOSITORY)
AUTH_SERVICE = AuthService()