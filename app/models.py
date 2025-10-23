from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class RiskLevel(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"

class HeartDiseaseFeatures(BaseModel):
    age: int = Field(..., ge=0, le=120, description="Age in years")
    sex: int = Field(..., ge=0, le=1, description="Sex (1=male, 0=female)")
    cp: int = Field(..., ge=0, le=3, description="Chest pain type 0-3")
    trestbps: int = Field(..., ge=0, le=250, description="Resting BP")
    chol: int = Field(..., ge=0, le=600, description="Serum cholesterol mg/dl")
    fbs: int = Field(..., ge=0, le=1, description="Fasting blood sugar > 120mg/dl")
    restecg: int = Field(..., ge=0, le=2, description="Resting ECG results")
    thalach: int = Field(..., ge=60, le=220, description="Max heart rate")
    exang: int = Field(..., ge=0, le=1, description="Exercise induced angina")
    oldpeak: float = Field(..., ge=0, le=6.2, description="ST depression")
    slope: int = Field(..., ge=0, le=2, description="Slope 0-2")
    ca: int = Field(..., ge=0, le=4, description="Number of vessels (0-4)")
    thal: int = Field(..., ge=0, le=3, description="Thalassemia 0-3")

class PredictionResponse(BaseModel):
    prediction: int
    probability: float
    knn_prediction: int
    knn_probability: float
    rf_prediction: int
    rf_probability: float
    risk_level: RiskLevel
    prediction_id: int
    created_at: datetime

class PredictionHistory(BaseModel):
    id: int
    age: int
    sex: int
    prediction: int
    probability: float
    risk_level: RiskLevel
    created_at: datetime

class PredictionListResponse(BaseModel):
    predictions: List[PredictionHistory]
    total: int
    pages: int
    current_page: int
    per_page: int
