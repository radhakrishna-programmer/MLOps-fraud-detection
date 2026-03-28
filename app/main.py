from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

model = joblib.load("models/model.pkl")

# Define input format
class Transaction(BaseModel):
    data: list

@app.get("/")
def home():
    return {"message": "Fraud Detection API is running"}

@app.post("/predict")
def predict(transaction: Transaction):
    prediction = model.predict([transaction.data])
    return {"prediction": int(prediction[0])}