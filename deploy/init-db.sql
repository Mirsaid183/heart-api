BEGIN;

CREATE SCHEMA IF NOT EXISTS public;
SET search_path TO public;

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    age INT NOT NULL,
    sex INT NOT NULL,
    cp INT NOT NULL,
    trestbps INT NOT NULL,
    chol INT NOT NULL,
    fbs INT NOT NULL,
    restecg INT NOT NULL,
    thalach INT NOT NULL,
    exang INT NOT NULL,
    oldpeak FLOAT NOT NULL,
    slope INT NOT NULL,
    ca INT NOT NULL,
    thal INT NOT NULL,
    prediction INT NOT NULL,
    probability FLOAT NOT NULL,
    knn_prediction INT NOT NULL,
    knn_probability FLOAT NOT NULL,
    rf_prediction INT NOT NULL,
    rf_probability FLOAT NOT NULL,
    risk_level VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_predictions_created_at ON predictions(created_at);
CREATE INDEX IF NOT EXISTS idx_predictions_prediction ON predictions(prediction);

COMMIT;
