from flask import Flask, render_template, redirect, url_for, flash, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from forms import RegistrationForm, LoginForm, QuestionnaireForm
from models import db, User, Result
from utils import calculate_risk_score
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY','dev-secret-key')
DATABASE_URL = os.environ.get('DATABASE_URL','sqlite:///heart_app.db')
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
bcrypt = Bcrypt(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET','POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        pw_hash = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(
            name=form.name.data,
            email=form.email.data,
            password=pw_hash,
            age=form.age.data,
            sex=form.sex.data,
            city=form.city.data,
            weight=form.weight.data,
            height=form.height.data,
            smoker=form.smoker.data,
            diabetes=form.diabetes.data
        )
        db.session.add(user)
        db.session.commit()
        flash('Conta criada com sucesso. Faça login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET','POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            session['user_id'] = user.id
            flash('Login realizado.', 'success')
            return redirect(url_for('dashboard'))
        flash('Credenciais inválidas.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('Você saiu.', 'info')
    return redirect(url_for('index'))

def current_user():
    if 'user_id' in session:
        return User.query.get(session['user_id'])
    return None

@app.route('/dashboard')
def dashboard():
    user = current_user()
    if not user:
        return redirect(url_for('login'))
    results = Result.query.filter_by(user_id=user.id).order_by(Result.created_at.desc()).all()
    return render_template('dashboard.html', user=user, results=results)

@app.route('/questionnaire', methods=['GET','POST'])
def questionnaire():
    user = current_user()
    if not user:
        return redirect(url_for('login'))
    form = QuestionnaireForm()
    if form.validate_on_submit():
        # Collect inputs needed for simple risk calculation
        inputs = {
            'age': user.age,
            'sex': 1 if user.sex == 'M' else 0,
            'smoker': 1 if user.smoker else 0,
            'diabetes': 1 if user.diabetes else 0,
            'bmi': round(user.weight / ((user.height/100)**2),1) if user.height>0 else 0,
            'chest_pain': form.chest_pain.data,
            'exercise_angina': form.exercise_angina.data,
            'resting_bp': form.resting_bp.data,
            'cholesterol': form.cholesterol.data
        }
        percent = calculate_risk_score(inputs)
        # save result
        res = Result(user_id=user.id, score=percent, details=str(inputs))
        db.session.add(res)
        db.session.commit()
        return redirect(url_for('result', result_id=res.id))
    return render_template('questionnaire.html', form=form, user=user)

@app.route('/result/<int:result_id>')
def result(result_id):
    user = current_user()
    if not user:
        return redirect(url_for('login'))
    res = Result.query.get_or_404(result_id)
    return render_template('result.html', user=user, result=res)

if __name__ == '__main__':
    app.run(debug=True)
