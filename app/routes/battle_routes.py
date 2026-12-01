from flask import Blueprint, session, render_template, redirect, url_for, request
from app.forms.battle_form_hidden import BattleFormHidden
from app.routes.auth_routes import login_requerido
from app.models.battle_model import Battle, _Participants
from app.config.deps import BATTLE_SERVICE, POKEMON_SERVICE
from functools import wraps
import random

battle_bp = Blueprint("battle_routes", __name__)

def battle_data_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "battle" not in session:
            return redirect(url_for("auth_routes.index"))
        return func(*args, **kwargs)

    return wrapper

@battle_bp.route("/battleRandom", methods=["GET"])
@login_requerido
def battle_random():

    pokemons = POKEMON_SERVICE.get_all_pkm()


    pkm = random.choice(pokemons)

    result, success = BATTLE_SERVICE.battle_random(
        pkm.name.lower()
    )

    if not success:
        return redirect(url_for("pokemon_routes.pkm_list"))

    battle = Battle(
        participants=[
            _Participants(session["name"], result[0]),
            _Participants("CPU", result[1])
        ],
        turns=[]
    )

    session["battle"] = battle

    return redirect(url_for("battle_routes.battle"))


@battle_bp.route("/battle", methods=["GET", "POST"])
@login_requerido
@battle_data_requerido
def battle():
    battle : Battle = session.get("battle")
    msgs = battle.log()
    
    if request.method == "POST":
        move = request.form.get("move_name", "").strip()
        
        BATTLE_SERVICE.play_turn(battle, move)
        
        session['battle'] = battle
        
        if battle.winner is not None:
            BATTLE_SERVICE.battle_tojson(battle)
            
        
        return redirect(url_for("battle_routes.battle"))
    
    battle_form = BattleFormHidden(prefix="hidden-")
    battle_form.pokemon.data = battle.participants[0].pkm.name

    return render_template(
        "battle.html",
        pkmAtq=battle.participants[0].pkm,
        pkmAtq_hp=battle.current_hp(0),
        pkmDef=battle.participants[1].pkm,
        pkmDef_hp=battle.current_hp(1),
        msg=msgs[-2:] if battle.turns else [],
        over=(
            battle.participants[battle.winner].name
            if battle.winner is not None else None
        ),
        battle_form=battle_form
    )