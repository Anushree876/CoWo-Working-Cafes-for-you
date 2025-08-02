from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.fields.numeric import IntegerField
from wtforms.fields.simple import PasswordField
from wtforms.validators import DataRequired,URL
from flask_ckeditor import CKEditorField


class AddCafe(FlaskForm):
    cafe_name=StringField("Cafe Name",validators=[DataRequired()])
    wifi_power=IntegerField("Wifi Strength (1 to 5)",validators=[DataRequired()])
    img_url=StringField("Product Image URL",validators=[DataRequired()])
    description=CKEditorField("Description",validators=[DataRequired()])
    coffee=IntegerField("Coffee Strength (1 to 5)",validators=[DataRequired()])
    location=StringField("Google Location URL ",validators=[DataRequired()])
    open_time=StringField("Opening time",validators=[DataRequired()])
    close_time=StringField("Closing timeL",validators=[DataRequired()])
    submit=SubmitField("Add")