import sqlite3

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.stocks import fetch_stock_data


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": "Shadow Hedge Fund Running"
    }


@app.get("/stocks")
def get_stocks():

    return fetch_stock_data()

@app.get("/predictions")
def get_predictions():

    connection = sqlite3.connect(
        "shadow_fund.db"
    )

    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        ticker,
        prediction,
        confidence,
        explanation,
        created_at
    FROM predictions
    ORDER BY created_at DESC
    LIMIT 10
    """)

    rows = cursor.fetchall()

    connection.close()

    predictions = []

    for row in rows:

        predictions.append({
            "ticker": row[0],
            "prediction": row[1],
            "confidence": row[2],
            "explanation": row[3],
            "created_at": row[4]
        })

    return predictions
