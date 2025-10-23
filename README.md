# ---- General ----
APP_NAME="Heart Disease Prediction API"
APP_VERSION=1.0.0
CORS_ALLOW_ORIGINS=*

# ---- Server ----
PORT=8000
WORKERS=4
TIMEOUT=120

# ---- Database (Dev) ----
DATABASE_URL=sqlite:///./heart_predictions.db

# ---- Database (Prod Postgres) ----
# DATABASE_URL=postgresql://heartuser:heartpass@db:5432/heartdb

# ---- Optional pool tuning ----
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20
