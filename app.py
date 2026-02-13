from fastapi import FastAPI
from fastapi.responses import JSONResponse

from schema.user_input import PasswordInput
from schema.prediction_response import PasswordResponse
from model.predict import predict_password, model

app = FastAPI(title="🔐 Password Strength Classifier API")


@app.get("/")
def root():
    return {
        "service": "Password Strength Classifier API",
        "status": "active",
        "model_loaded": model is not None,
    }


@app.get("/health")
def health_check():
    if model is None:
        return JSONResponse(
            status_code=503,
            content={"status": "unhealthy", "message": "Model not loaded"},
        )
    return {"status": "healthy", "model": "loaded"}


@app.post("/predict", response_model=PasswordResponse)
def predict(data: PasswordInput):
    return predict_password(data)


