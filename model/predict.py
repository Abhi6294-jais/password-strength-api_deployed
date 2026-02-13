import os
import pickle
import numpy as np
from fastapi import HTTPException
from schema.user_input import PasswordInput

MODEL_VERSION='1.0.0'

# Load model & vectorizer
try:
    model_path = os.path.join(os.path.dirname(__file__), "password_strength_XGBoost_0.9405.pkl")
    with open(model_path, "rb") as f:
        model_package = pickle.load(f)

    model = model_package["model"]
    vectorizer = model_package["vectorizer"]

    MODEL_NAME = model_package.get("model_name", "XGBoost")
    MODEL_ACCURACY = model_package.get("accuracy", None)

    print(
        f"✅ Model loaded: {MODEL_NAME}"
        + (f" (accuracy={MODEL_ACCURACY:.4f})" if MODEL_ACCURACY else "")
    )

except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None
    vectorizer = None


def predict_password(data: PasswordInput):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded"
        )

    try:
        # TF-IDF features
        tfidf = vectorizer.transform([data.password]).toarray()

        # Structural features
        extra_features = np.array([[data.length, data.lowercase_freq]])

        # Combine features
        combined = np.append(tfidf, extra_features, axis=1)

        # Prediction
        pred = model.predict(combined)[0]
        proba = model.predict_proba(combined)[0]

        strength_map = {0: "weak", 1: "medium", 2: "strong"}
        strength = strength_map[pred]

        class_probs = {
            "weak": float(proba[0]),
            "medium": float(proba[1]),
            "strong": float(proba[2]),
        }

        features = {
            "length": data.length,
            "lowercase_freq": data.lowercase_freq,
            "has_uppercase": data.has_uppercase,
            "has_digit": data.has_digit,
            "has_special": data.has_special,
        }

        return {
            "password": data.password,
            "strength": strength,
            "confidence": float(max(proba)),
            "class_probabilities": class_probs,
            "features": features,
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
