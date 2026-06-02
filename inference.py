import joblib
import pandas as pd
import logging

logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

model = joblib.load("model.pkl")

sample_data = pd.DataFrame([{
    "mean radius": 14.0,
    "mean texture": 20.0,
    "mean perimeter": 90.0,
    "mean area": 600.0,
    "mean smoothness": 0.10,
    "mean compactness": 0.10,
    "mean concavity": 0.10,
    "mean concave points": 0.05,
    "mean symmetry": 0.20,
    "mean fractal dimension": 0.06,
    "radius error": 0.4,
    "texture error": 1.2,
    "perimeter error": 2.5,
    "area error": 40.0,
    "smoothness error": 0.005,
    "compactness error": 0.02,
    "concavity error": 0.02,
    "concave points error": 0.01,
    "symmetry error": 0.02,
    "fractal dimension error": 0.003,
    "worst radius": 16.0,
    "worst texture": 25.0,
    "worst perimeter": 105.0,
    "worst area": 800.0,
    "worst smoothness": 0.14,
    "worst compactness": 0.25,
    "worst concavity": 0.30,
    "worst concave points": 0.12,
    "worst symmetry": 0.30,
    "worst fractal dimension": 0.08
}])

prediction = model.predict(sample_data)

logging.info(
    f"Input={sample_data.to_dict()}, Prediction={prediction.tolist()}"
)

print("Prediction:", prediction)