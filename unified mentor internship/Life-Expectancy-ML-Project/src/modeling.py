import joblib
import pandas as pd

model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")

def predict_life_expectancy(input_dict):
    df = pd.DataFrame([input_dict])
    scaled = scaler.transform(df)
    prediction = model.predict(scaled)
    return prediction[0]