from flask_wtf import FlaskForm
from wtforms import SubmitField, HiddenField
from wtforms.validators import DataRequired

class BattleFormHidden(FlaskForm):
    pokemon = HiddenField(
        validators=[
            DataRequired(message="You must enter a Pokémon name.")
        ]
    )

    submit = SubmitField("Another Battle")