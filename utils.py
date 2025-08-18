def calculate_risk_score(data):
    '''
    Simple explainable weighted score for demo purposes.
    data: dict with keys: age, sex, smoker, diabetes, bmi, chest_pain, exercise_angina, resting_bp, cholesterol
    Returns a percentage 0-100.
    '''
    score = 0.0
    # age weight
    score += max(0, (data.get('age',0)-30)) * 0.6
    # sex (male higher baseline)
    score += data.get('sex',0) * 3.0
    # smoker
    score += data.get('smoker',0) * 8.0
    # diabetes
    score += data.get('diabetes',0) * 6.0
    # bmi
    bmi = data.get('bmi',0)
    if bmi >= 30:
        score += 7.0
    elif bmi >= 25:
        score += 3.0
    # chest pain & exercise angina
    score += int(data.get('chest_pain',0)) * 10.0
    score += int(data.get('exercise_angina',0)) * 8.0
    # resting bp
    score += max(0, (data.get('resting_bp',0)-120)) * 0.05
    # cholesterol
    score += max(0, (data.get('cholesterol',0)-200)) * 0.02

    # normalize roughly to 0-100
    percent = min(100.0, round(score,1))
    return percent
