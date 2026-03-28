import joblib

# Load model
model = joblib.load("models/model.pkl")

def predict(data):
    result = model.predict([data])
    return result

# Example test (optional)
if __name__ == "__main__":
    sample = [0]*30  # dummy input (must match feature count)
    prediction = predict(sample)
    print("Prediction:", prediction)