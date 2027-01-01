
import os
import joblib
import numpy as np
import pandas as pd

from src.severity import calculate_severity

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "xgboost.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "models", "label_encoder.pkl")
FEATURE_PATH = os.path.join(BASE_DIR, "models", "feature_columns.pkl")
def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("XGBoost model not found.")

    if not os.path.exists(ENCODER_PATH):
        raise FileNotFoundError("Label encoder not found.")
    model = joblib.load(MODEL_PATH)
    label_encoder = joblib.load(ENCODER_PATH)
    if os.path.exists(FEATURE_PATH):
        feature_columns = joblib.load(FEATURE_PATH)
    else:
        feature_columns = model.get_booster().feature_names
    if not feature_columns:
        raise ValueError(
            "Feature names unavailable. Save feature_columns.pkl "
            "using the original training feature order."
        )
    return model, label_encoder, feature_columns
def predict_dataframe(df):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")
    if df.empty:
        raise ValueError("The uploaded dataset is empty.")
    df = df.copy()
    df.columns = df.columns.str.strip()
    if df.columns.duplicated().any():
        raise ValueError("Dataset contains duplicate column names.")
    if "Destination Port" in df.columns:
        df.drop(columns=["Destination Port"], inplace=True)
    if "Label" in df.columns:
        df.drop(columns=["Label"], inplace=True)
    model, label_encoder, feature_columns = load_model()
    missing_columns = [
        col for col in feature_columns if col not in df.columns
    ]
    extra_columns = [
        col for col in df.columns if col not in feature_columns
    ]
    if missing_columns:
        raise ValueError(
            f"Missing required features: {missing_columns}"
        )
    if extra_columns:
        raise ValueError(
            f"Unexpected features found: {extra_columns}"
        )
    X = df[feature_columns].copy()
    X = X.apply(pd.to_numeric, errors="coerce")
    X.replace([np.inf, -np.inf], np.nan, inplace=True)
    if X.isna().any().any():
        raise ValueError(
            "Input contains missing or non-numeric feature values."
        )
    X = X.astype(np.float32)
    predictions = model.predict(X)
    probabilities = model.predict_proba(X)
    predicted_labels = label_encoder.inverse_transform(
        predictions.astype(int)
    )
    confidences = np.max(probabilities, axis=1)
    results = df.copy()
    results["Predicted Attack"] = predicted_labels
    results["Confidence"] = confidences
    severity_results = [
        calculate_severity(attack, float(confidence))
        for attack, confidence in zip(
            predicted_labels, confidences
        )
    ]
    results["Impact Score"] = [
        result["impact_score"] for result in severity_results
    ]
    results["Severity Score"] = [
        result["severity_score"] for result in severity_results
    ]
    results["Severity"] = [
        result["severity"] for result in severity_results
    ]
    return results
def predict_csv(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    df = pd.read_csv(file_path, low_memory=False)
    return predict_dataframe(df)
