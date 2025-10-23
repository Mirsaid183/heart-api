from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db, PredictionRecord
from app.predict import make_prediction
from app.models import (
    HeartDiseaseFeatures,
    PredictionResponse,
    PredictionListResponse,
    PredictionHistory,
)

router = APIRouter()

@router.get("/")
def api_root():
    return {"message": "Heart Disease Prediction API v1"}

@router.post("/predict", response_model=PredictionResponse)
def predict(features: HeartDiseaseFeatures, db: Session = Depends(get_db)):
    try:
        return make_prediction(features.dict(), db)
    except Exception as e:
        import traceback
        print("🔥 Prediction error:", e)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.get("/predictions/{prediction_id}", response_model=PredictionResponse)
def get_prediction(prediction_id: int, db: Session = Depends(get_db)):
    p = db.query(PredictionRecord).filter(PredictionRecord.id == prediction_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Prediction not found")

    # inline risk calculation
    risk = "High" if p.probability > 0.5 else "Low"

    return PredictionResponse(
        prediction=p.prediction,
        probability=p.probability,
        knn_prediction=p.knn_prediction,
        knn_probability=p.knn_probability,
        rf_prediction=p.rf_prediction,
        rf_probability=p.rf_probability,
        risk_level=risk,
        prediction_id=p.id,
        created_at=p.created_at,
    )

@router.get("/predictions", response_model=PredictionListResponse)
def list_predictions(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * per_page
    rows = db.query(PredictionRecord).order_by(PredictionRecord.created_at.desc()) \
        .limit(per_page).offset(offset).all()
    total = db.query(PredictionRecord).count()
    total_pages = (total + per_page - 1) // per_page

    predictions = [
        PredictionHistory(
            id=p.id,
            age=p.age,
            sex=p.sex,
            prediction=p.prediction,
            probability=p.probability,
            risk_level="High" if p.probability > 0.5 else "Low",
            created_at=p.created_at,
        )
        for p in rows
    ]
    return PredictionListResponse(
        predictions=predictions,
        total=total,
        pages=total_pages,
        current_page=page,
        per_page=per_page,
    )

@router.post("/train")
def retrain(db: Session = Depends(get_db)):
    from app.train import train_and_save_models
    try:
        train_and_save_models()
        return {"message": "Models retrained successfully"}
    except Exception as e:
        import traceback
        print("🔥 Retrain error:", e)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Training failed: {str(e)}")
