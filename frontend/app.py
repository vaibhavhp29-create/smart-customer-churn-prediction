import streamlit as st
import requests
import pandas as pd

st.title("Smart Customer Churn Prediction")

st.write("Predict whether a customer is likely to leave the company.")

st.header("Customer Information")
gender = st.selectbox("Gender", ["Male", "Female"])

tenure = st.number_input("Tenure (months)", min_value=0, max_value=72, value=12)

MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0, value=85.5)

TotalCharges = st.number_input("Total Charges", min_value=0.0, value=1026.0)

Contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
Partner = st.selectbox("Partner", ["Yes", "No"])

Dependents = st.selectbox("Dependents", ["Yes", "No"])

SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])

PhoneService = st.selectbox("Phone Service", ["Yes", "No"])

MultipleLines = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])

InternetService = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

OnlineSecurity = st.selectbox(
    "Online Security", ["Yes", "No", "No internet service"]
)

OnlineBackup = st.selectbox(
    "Online Backup", ["Yes", "No", "No internet service"]
)

DeviceProtection = st.selectbox(
    "Device Protection", ["Yes", "No", "No internet service"]
)

TechSupport = st.selectbox(
    "Tech Support", ["Yes", "No", "No internet service"]
)

StreamingTV = st.selectbox(
    "Streaming TV", ["Yes", "No", "No internet service"]
)

StreamingMovies = st.selectbox(
    "Streaming Movies", ["Yes", "No", "No internet service"]
)

PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])

PaymentMethod = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)
if st.button("Predict Churn"):

    customer_data = {
        "gender": gender,
        "SeniorCitizen": SeniorCitizen,
        "Partner": Partner,
        "Dependents": Dependents,
        "tenure": tenure,
        "PhoneService": PhoneService,
        "MultipleLines": MultipleLines,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "OnlineBackup": OnlineBackup,
        "DeviceProtection": DeviceProtection,
        "TechSupport": TechSupport,
        "StreamingTV": StreamingTV,
        "StreamingMovies": StreamingMovies,
        "Contract": Contract,
        "PaperlessBilling": PaperlessBilling,
        "PaymentMethod": PaymentMethod,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=customer_data
    )

    if response.status_code == 200:
        result = response.json()
        st.success(f"Churn Prediction: {result['churn_prediction']}")

    else:
        st.error("Something went wrong!")
st.header("Prediction History")

if st.button("Show Prediction History"):

    response = requests.get("http://127.0.0.1:8000/history")

    if response.status_code == 200:

        data = response.json()

        history = data["history"]

        if history:
            df = pd.DataFrame(history)
            st.dataframe(df)
        else:
            st.info("No prediction history found.")

    else:
        st.error("Could not fetch prediction history.")
    