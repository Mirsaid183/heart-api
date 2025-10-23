#!/bin/bash
set -e

echo "-------------------------------------------"
echo "🚀 Starting Heart Disease Prediction API..."
echo "-------------------------------------------"

# If using external Postgres, wait for it
if [ "$DATABASE_URL" != "sqlite:///./heart_predictions.db" ]; then
  echo "Waiting for database..."
  until nc -z ${DB_HOST:-db} ${DB_PORT:-5432}; do
    echo "Database not ready, waiting..."
    sleep 2
  done
  echo "✅ Database ready!"
fi

# Ensure model dir exists (inside container code path)
mkdir -p /app/app/models
chmod 775 /app/app/models

# Initialize DB & train models only if missing
MODEL_FILE="/app/app/models/heart_models.pkl"
if [ ! -f "$MODEL_FILE" ]; then
  echo "🧠 No model found — initializing DB and training..."
  python -c "
from app.database import Base, engine
from app.train import train_and_save_models
Base.metadata.create_all(bind=engine)
train_and_save_models()
print('✅ Database initialized and models trained!')
"
else
  echo "✅ Existing model found — skipping retraining."
fi

echo "🚀 Launching FastAPI via Gunicorn..."
exec "$@"
