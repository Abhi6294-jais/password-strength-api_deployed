# 🔐 Password Strength Classifier API

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95%2B-green)
![XGBoost](https://img.shields.io/badge/XGBoost-Powered-orange)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)

A high-performance, machine-learning-powered API for evaluating password strength. Built with **FastAPI** and **XGBoost**, this service analyzes passwords based on structural features and character composition to classify them as **Weak**, **Medium**, or **Strong**.

## 🚀 Features

- **Real-time Prediction**: Instant password strength analysis.
- **Detailed Insights**: Returns confidence scores, class probabilities, and extracted feature metrics.
- **Feature Extraction**: Automatically calculates:
  - Password length
  - Lowercase/Uppercase frequency
  - Digit and special character presence
- **Production Ready**: Includes health checks (`/health`) and structured error handling.
- **Containerized**: Docker support for easy deployment.

## 📂 Project Structure

```
Password_checker-api-final/
├── app.py                      # Main FastAPI application
├── Dockerfile                  # Container configuration
├── requirements.txt            # Python dependencies
├── model/
│   ├── predict.py              # Prediction logic & model loading
│   └── password_strength_XGBoost_0.9405.pkl  # Pre-trained XGBoost model
└── schema/
    ├── user_input.py           # Request Pydantic models
    └── prediction_response.py  # Response Pydantic models
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.9+
- pip

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/password-strength-api.git
cd password-strength-api
```

### 2. Create a Virtual Environment
```bash
python -m venv myenv
# Windows
myenv\Scripts\activate
# Linux/Mac
source myenv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Running the API

Start the server using Uvicorn:

```bash
uvicorn app:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

## 📖 API Documentation

FastAPI provides an interactive API documentation:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Endpoints

#### `GET /`
Returns service status.

#### `GET /health`
Health check to verify if the model is loaded and service is running.

#### `POST /predict`
Analyze a password.

**Request Body:**
```json
{
  "password": "MySecretPassword123!"
}
```

**Response:**
```json
{
  "password": "MySecretPassword123!",
  "strength": "strong",
  "confidence": 0.98,
  "class_probabilities": {
    "weak": 0.01,
    "medium": 0.01,
    "strong": 0.98
  },
  "features": {
    "length": 20,
    "lowercase_freq": 0.75,
    "has_uppercase": true,
    "has_digit": true,
    "has_special": true
  }
}
```

## 🐳 Docker Support

Build the Docker image:
```bash
docker build -t password-api .
```

Run the container:
```bash
docker run -p 8000:8000 password-api
```

## 🧠 Model Details

The API uses a pre-trained **XGBoost** classifier (accuracy ~94%) trained on a labeled dataset of passwords. It utilizes TF-IDF vectorization for text analysis combined with structural features (length, character types) for robust predictions.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
