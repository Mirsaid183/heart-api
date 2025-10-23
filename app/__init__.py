from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
import os

from app.main import router as main_router
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=os.getenv("APP_NAME", "Heart Disease Prediction API"),
    description="Predicts heart disease using an ensemble of KNN + Random Forest.",
    version=os.getenv("APP_VERSION", "1.0.0"),
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ALLOW_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health/root
@app.get("/health")
def health():
    return {"status": "healthy", "service": "heart-disease-api"}

@app.get("/")
def root():
    return {"message": "Heart Disease Prediction API", "version": app.version}

# Mount API router
app.include_router(main_router, prefix="/api/v1")
