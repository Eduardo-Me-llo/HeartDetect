from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField, FloatField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, Length, NumberRange

class RegistrationForm(FlaskForm):
    name = StringField('Nome', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    age = IntegerField('Idade', validators=[DataRequired(), NumberRange(min=0, max=120)])
    sex = SelectField('Sexo', choices=[('M','Masculino'),('F','Feminino')])
    city = StringField('Cidade')
    weight = FloatField('Peso (kg)', validators=[DataRequired()])
    height = FloatField('Altura (cm)', validators=[DataRequired()])
    smoker = BooleanField('Fumante')
    diabetes = BooleanField('Diabetes')
    submit = SubmitField('Registrar')

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired()])
    submit = SubmitField('Entrar')

class QuestionnaireForm(FlaskForm):
    chest_pain = SelectField('Dor no peito?', choices=[('0','Não'),('1','Sim')], validators=[DataRequired()])
    exercise_angina = SelectField('Angina induzida por exercício?', choices=[('0','Não'),('1','Sim')], validators=[DataRequired()])
    resting_bp = IntegerField('Pressão arterial sistólica (mm Hg)', validators=[DataRequired(), NumberRange(min=50, max=250)])
    cholesterol = IntegerField('Colesterol total (mg/dL)', validators=[DataRequired(), NumberRange(min=100, max=500)])
    submit = SubmitField('Enviar')
