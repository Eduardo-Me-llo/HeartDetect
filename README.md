# Heart Disease Detection - Starter Flask App

This is a starter implementation of a **Heart Disease Detection** web app built with Flask and SQLite,
designed to be easy to run locally and to migrate to AWS RDS (PostgreSQL/MySQL) later.

## Features
- User registration and login (passwords hashed with bcrypt).
- Dynamic questionnaire flow (simple demo).
- Risk calculation (simple, explainable weighted-score function).
- Result page with a Chart.js progress bar.
- SQLite by default; supports configuring an external database via `DATABASE_URL`.
- Modular structure (easy to extend with ML model trained using Heart Disease UCI dataset).

## Quickstart (local)
1. Create a Python 3.11 virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # mac/linux
venv\Scripts\activate    # windows
```

2. Install requirements:
```bash
pip install -r requirements.txt
```

3. Initialize DB and run:
```bash
export FLASK_APP=app.py
flask run
```
Open http://127.0.0.1:5000

## Switching to AWS RDS (overview)
1. Provision an RDS instance (Postgres or MySQL) in AWS.
2. Configure security groups to allow your app's IP or VPC.
3. Set `DATABASE_URL` environment variable, e.g.:
   - Postgres: `postgresql://username:password@host:port/dbname`
   - MySQL: `mysql+pymysql://username:password@host:port/dbname`
4. Install additional DB driver if needed (`psycopg2-binary` for Postgres, `pymysql` for MySQL).
5. Run migrations (or use `flask shell` to create tables).
6. (Optional) Use AWS Secrets Manager for DB credentials and IAM roles for more secure setup.

Detailed migration steps and a checklist are included at the end of this README (see *AWS_MIGRATION.md*).

## Notes
- The risk calculation currently uses a weighted scoring function in `utils.py`.
- To integrate a trained ML model, replace `utils.calculate_risk_score` with a model prediction and persist the model file.
