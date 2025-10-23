# ❤️ Heart Disease Prediction API

An end-to-end Machine Learning API that predicts the likelihood of heart disease using ensemble models (KNN + Random Forest).  
Built with **FastAPI**, **SQLAlchemy**, and **scikit-learn** — fully containerized and ready for production.

---

## 🚀 Features
- 🧮 **Ensemble ML Models** — Combines KNN and Random Forest for robust prediction.
- 🧹 **Automatic Preprocessing** — Scales numeric features and encodes categorical ones.
- 💾 **Database Integration** — Saves all predictions with metadata in SQLite/PostgreSQL.
- 🧰 **REST API** — Clean JSON endpoints via FastAPI.
- 🔄 **Retraining Endpoint** — `/api/v1/train` allows on-demand retraining.
- 📊 **Interactive Docs** — Swagger UI at `/docs` and ReDoc at `/redoc`.
- 🧠 **CORS Enabled** — Ready for frontend or mobile integration.

---

## 📦 Project Structure

heart-api/
├── app/
│ ├── init.py
│ ├── main.py # API routes
│ ├── train.py # Model training logic
│ ├── predict.py # Prediction + preprocessing
│ ├── models.py # Pydantic models (schemas)
│ ├── database.py # SQLAlchemy ORM setup
│ ├── heart.csv # Dataset (for local retraining)
│ └── models/ # Saved models (.pkl, .joblib)
│
├── docker/ # Docker config
│ ├── Dockerfile
│ ├── docker-compose.yml
│ ├── nginx.conf
│ └── .dockerignore
│
├── deploy/ # Deployment scripts
│ ├── entrypoint.sh
│ ├── gunicorn_conf.py
│ └── init-db.sql
│
├── .env # Environment variables
├── requirements.txt # Python dependencies
└── README.md

---

## ⚙️ Installation (Local)

```bash
# Clone the repo
git clone https://github.com/<your-username>/heart-api.git
cd heart-api

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the API
python main.py

🧪 Example Request
curl -X POST "http://localhost:8000/api/v1/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 52,
    "sex": 1,
    "cp": 0,
    "trestbps": 125,
    "chol": 212,
    "fbs": 0,
    "restecg": 1,
    "thalach": 168,
    "exang": 0,
    "oldpeak": 1.0,
    "slope": 2,
    "ca": 0,
    "thal": 2
  }'

  Response:

{
  "prediction": 1,
  "probability": 0.9675,
  "risk_level": "High"
}

🐳 Run with Docker
docker compose up --build

🧠 Tech Stack

FastAPI for the REST API

scikit-learn for ML models

SQLAlchemy for ORM

Docker + Gunicorn + Nginx for production

pandas, joblib, numpy for preprocessing

🧰 Future Improvements

Add live monitoring with Prometheus & Grafana

Integrate MLflow for model tracking

Implement auto retraining pipeline

Deploy to AWS / GCP
