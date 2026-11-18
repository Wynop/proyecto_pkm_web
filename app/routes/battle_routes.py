from flask import Blueprint, session, render_template, redirect, url_for

from app.routes.auth_routes import login_requerido
from functools import wraps

battle_bp = Blueprint("battle_routes", __name__)

def battle_data_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "battle" not in session:
            return redirect(url_for("auth_routes.index"))
        return func(*args, **kwargs)

    return wrapper

@battle_bp.route("/battle")
@login_requerido
@battle_data_requerido
def battle():
    battle_data = session.get("battle")
    

    return render_template(
        "battle.html",
        pkmAtq=battle_data[0],
        pkmDef=battle_data[1],
        pkmAtqMoves=battle_data[0].move_set
    )