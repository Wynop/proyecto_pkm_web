from flask import Blueprint, session, render_template, redirect, url_for, request
from app.forms.battle_form_hidden import BattleFormHidden
from app.routes.auth_routes import login_requerido
from app.models.battle_model import Battle
from app.config.deps import BATTLE_SERVICE
from functools import wraps

battle_bp = Blueprint("battle_routes", __name__)

def battle_data_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "battle" not in session:
            return redirect(url_for("auth_routes.index"))
        return func(*args, **kwargs)

    return wrapper

@battle_bp.route("/battle", methods=["GET", "POST"])
@login_requerido
@battle_data_requerido
def battle():
    battle_data : Battle = session.get("battle")
    
    if request.method == "POST":
        move = request.form.get("move_name", "").strip()
        
        turn_res = BATTLE_SERVICE.play_turn(battle_data, move)

        battle = turn_res[0]
        
        msgs = battle.log()
        
        session['battle'] = battle

        battle_form = BattleFormHidden(prefix="hidden-")
        battle_form.pokemon.data = battle.participants[0].pkm.pkm.name
        
        if battle.winner is not None:
            BATTLE_SERVICE.battle_tojson(battle)
            return render_template(
                            "battle.html",
                            pkmAtq=battle_data.participants[0].pkm,
                            pkmDef=battle_data.participants[1].pkm,
                            msg=[msgs[-2],msgs[-1]] if turn_res[1] else ["Cannot continue the battle because one of the Pokémon has already fainted."],
                            over=battle.participants[battle.winner].name,
                            battle_form=battle_form
                        )
            
        
        return render_template(
                "battle.html",
                pkmAtq=battle_data.participants[0].pkm,
                pkmDef=battle_data.participants[1].pkm,
                msg=[msgs[-2],msgs[-1]]
            )
        
    return render_template(
        "battle.html",
        pkmAtq=battle_data.participants[0].pkm,
        pkmDef=battle_data.participants[1].pkm,
        
    )