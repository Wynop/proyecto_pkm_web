from flask import Blueprint, request, render_template, redirect, url_for, session

from app.config.constants import PokemonType
from app.forms.battle_from import BattleForm
from app.forms.filter_form import PokemonFilterForm
from app.forms.battle_form_hidden import BattleFormHidden
from app.config.deps import BATTLE_SERVICE, POKEMON_SERVICE
from app.routes.auth_routes import login_requerido
from app.models.battle_model import Battle, _Participants

pokemon_bp = Blueprint("pokemon_routes", __name__)


@pokemon_bp.route("/pkm-list", methods=["GET", "POST"])
@login_requerido
def pkm_list():
    session.pop("battle", None)
    battle_form = BattleForm(prefix="battle-")
    filter_form = PokemonFilterForm(prefix="filter-")
    battle_hidden_form = BattleFormHidden(prefix="hidden-")

    filter_form.type.choices = [("", "All types")] + [
        (pokemon_type.value, pokemon_type.value.capitalize())
        for pokemon_type in PokemonType
    ]

    name = request.args.get("name", "").strip().lower()
    pkm_type = request.args.get("type", "")

    if request.method == "POST":
        if battle_form.submit.data and battle_form.validate():
            battleGen = BATTLE_SERVICE.battle_random(
                battle_form.pokemon.data.lower()
            )
            
            session["battle"] = Battle([_Participants(session.get('name'), battleGen[0][0]),_Participants('CPU', battleGen[0][1])], [])

            if battleGen[1]:
                return redirect(url_for("battle_routes.battle"))

            errorBattle = battleGen[0]

        elif battle_hidden_form.submit.data and battle_hidden_form.validate():
            battleGen = BATTLE_SERVICE.battle_random(
                battle_hidden_form.pokemon.data.lower()
            )
            
            session["battle"] = Battle([_Participants(session.get('name'), battleGen[0][0]),_Participants('CPU', battleGen[0][1])], [])

            if battleGen[1]:
                return redirect(url_for("battle_routes.battle"))

            errorBattle = battleGen[0]

        elif filter_form.submit.data and filter_form.validate():
            filterName = filter_form.pokemon.data.lower() if filter_form.pokemon.data else ""
            filterType = filter_form.type.data

            params = {}

            if filterName:
                params["name"] = filterName

            if filterType:
                params["type"] = filterType

            return redirect(url_for("pokemon_routes.pkm_list", **params))

        else:
            errorBattle = None

        return render_template(
            "pkmList.html",
            data=POKEMON_SERVICE.get_all_pkm(),
            battle_form=battle_form,
            filter_form=filter_form,
            errorBattle=errorBattle,
            filter=(name, pkm_type)
        )

    if name or pkm_type:
        data = POKEMON_SERVICE.get_pkm_filtered(name, pkm_type)
    else:
        data = POKEMON_SERVICE.get_all_pkm()

    filter_form.pokemon.data = name
    filter_form.type.data = pkm_type

    return render_template(
        "pkmList.html",
        data=data,
        battle_form=battle_form,
        filter_form=filter_form,
        filter=(name, pkm_type)
    )


@pokemon_bp.route("/pkm/<int:id>")
@login_requerido
def pkm_data(id):
    session.pop("battle", None)
    return render_template("pkmData.html", pkm=POKEMON_SERVICE.get_pkm_id(id))
