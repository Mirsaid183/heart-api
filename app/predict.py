import pandas as pd
import joblib
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.train import get_feature_columns
from app.database import PredictionRecord
from app.models import PredictionResponse, RiskLevel

def determine_risk_level(prob: float) -> RiskLevel:
    if prob >= 0.75:
        return RiskLevel.high
    if prob >= 0.40:
        return RiskLevel.medium
    return RiskLevel.low


def preprocess_input(data: Dict[str, Any]) -> pd.DataFrame:
    """Preprocess input data to match the trained model's feature columns"""
    df = pd.DataFrame([data])
    feature_names = get_feature_columns()

    categorical_features = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal']
    df = pd.get_dummies(df, columns=categorical_features)

    # Align columns with model features
    df = df.reindex(columns=feature_names, fill_value=0)

    return df


def make_prediction(data: Dict[str, Any], db: Session) -> PredictionResponse:
    """Run inference using the trained models"""
    model_data = joblib.load("app/models/heart_models.pkl")

    scaler = model_data["scaler"]
    knn_model = model_data["knn"]
    rf_model = model_data["rf"]
    feature_names = model_data["feature_names"]

    # Preprocess and align
    X = preprocess_input(data)

    # Ensure order matches training
    X = X[feature_names]

    # Scale the entire feature matrix (same as in training)
    X_scaled = pd.DataFrame(scaler.transform(X), columns=feature_names, index=X.index)

    # Make predictions
    knn_pred = int(knn_model.predict(X_scaled)[0])
    knn_prob = float(knn_model.predict_proba(X_scaled)[0][1])
    rf_pred = int(rf_model.predict(X_scaled)[0])
    rf_prob = float(rf_model.predict_proba(X_scaled)[0][1])

    # Ensemble (average probabilities)
    final_pred = 1 if (knn_pred + rf_pred) >= 1 else 0
    final_prob = (knn_prob + rf_prob) / 2.0
    risk_level = determine_risk_level(final_prob)

    # Save record
    rec = PredictionRecord(
        age=int(data.get("age", 0)),
        sex=int(data.get("sex", 0)),
        cp=int(data.get("cp", 0)),
        trestbps=int(data.get("trestbps", 0)),
        chol=int(data.get("chol", 0)),
        fbs=int(data.get("fbs", 0)),
        restecg=int(data.get("restecg", 0)),
        thalach=int(data.get("thalach", 0)),
        exang=int(data.get("exang", 0)),
        oldpeak=float(data.get("oldpeak", 0.0)),
        slope=int(data.get("slope", 0)),
        ca=int(data.get("ca", 0)),
        thal=int(data.get("thal", 0)),
        prediction=final_pred,
        probability=final_prob,
        knn_prediction=knn_pred,
        knn_probability=knn_prob,
        rf_prediction=rf_pred,
        rf_probability=rf_prob,
        risk_level=risk_level.value,
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)

    return PredictionResponse(
        prediction=final_pred,
        probability=final_prob,
        knn_prediction=knn_pred,
        knn_probability=knn_prob,
        rf_prediction=rf_pred,
        rf_probability=rf_prob,
        risk_level=risk_level,
        prediction_id=rec.id,
        created_at=rec.created_at,
    )
