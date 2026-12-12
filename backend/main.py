from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from backend.predict import predict_churn
import pandas as pd
from backend.database import get_db_connection

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Churn Prediction API is running!"}
class CustomerData(BaseModel):

    gender: str
    SeniorCitizen: int = Field(ge=0, le=1)

    Partner: str
    Dependents: str

    tenure: int = Field(ge=0, le=72)

    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str

    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)


@app.post("/predict")
def predict(customer: CustomerData):

    customer_df = pd.DataFrame([customer.model_dump()])

    try:
        result = predict_churn(customer_df)

        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO predictions (tenure, monthly_charges, prediction)
            VALUES (%s, %s, %s)
            """,
            (customer.tenure, customer.MonthlyCharges, str(result))
        )

        connection.commit()

        cursor.close()
        connection.close()

        return {"churn_prediction": result}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing the prediction."
        )
@app.get("/history")
def get_prediction_history():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, tenure, monthly_charges, prediction, created_at
        FROM predictions
        ORDER BY id DESC
        """
    )

    records = cursor.fetchall()

    history = []

    for record in records:
        history.append({
            "id": record[0],
            "tenure": record[1],
            "monthly_charges": float(record[2]),
            "prediction": record[3],
            "created_at": record[4]
        })

    cursor.close()
    connection.close()

    return {"history": history}
#  uvicorn backend.main:app --reload