import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from pathlib import Path
from loguru import logger

MODEL_DIR = Path("app/models")
MODEL_PATH = MODEL_DIR / "heart_models.pkl"

def get_feature_columns():
    """Load feature column names."""
    meta_path = MODEL_DIR / "feature_columns.pkl"
    return joblib.load(meta_path)

def train_and_save_models():
    """Train models and save them along with scaler and features."""
    df = pd.read_csv("app/heart.csv")

    # Separate features and labels
    X = df.drop("target", axis=1)
    y = df["target"]

    # Encode categorical features
    categorical_features = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal']
    X = pd.get_dummies(X, columns=categorical_features)

    # Save feature column names
    feature_names = X.columns.tolist()
    MODEL_DIR.mkdir(exist_ok=True, parents=True)
    joblib.dump(feature_names, MODEL_DIR / "feature_columns.pkl")

    # Scale ALL features (including dummies)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

    # Train models
    knn = KNeighborsClassifier(n_neighbors=9)
    rf = RandomForestClassifier(n_estimators=200, random_state=42)

    knn.fit(X_train, y_train)
    rf.fit(X_train, y_train)

    # Evaluate
    knn_acc = accuracy_score(y_test, knn.predict(X_test))
    rf_acc = accuracy_score(y_test, rf.predict(X_test))
    logger.info(f"KNN acc={knn_acc:.4f} | RF acc={rf_acc:.4f}")

    # Save all artifacts together
    joblib.dump({
        "scaler": scaler,
        "knn": knn,
        "rf": rf,
        "feature_names": feature_names
    }, MODEL_PATH)

    logger.success("✅ Models and scaler trained and saved successfully!")
