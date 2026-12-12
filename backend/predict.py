import joblib

model = joblib.load("models/churn_model.pkl")

print("Model loaded successfully!")

def predict_churn(customer_data):
    prediction = model.predict(customer_data)

    return prediction[0]