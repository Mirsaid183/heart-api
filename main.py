from app import app
from app.train import train_and_save_models
from pathlib import Path
import uvicorn

if __name__ == "__main__":
    model_path = Path("app/models/heart_models.pkl")
    if not model_path.exists():
        print("🧠 No model found — training models...")
        train_and_save_models()
    else:
        print("✅ Model exists — skipping retrain.")

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
