import yfinance as yf
import pandas as pd
import ta
import sqlite3

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from explanations import generate_explanation

# -----------------------------------
# DOWNLOAD STOCK DATA
# -----------------------------------

ticker = "AAPL"

df = yf.download(ticker, period="2y")

print(df.head())


# -----------------------------------
# FEATURE ENGINEERING
# -----------------------------------

# Daily percentage return
close_prices = df["Close"].squeeze()

df["Return"] = close_prices.pct_change()

df["MA5"] = close_prices.rolling(5).mean()

df["MA10"] = close_prices.rolling(10).mean()

df["Volatility"] = df["Return"].rolling(5).std()
# RSI
df["RSI"] = ta.momentum.RSIIndicator(
    close=close_prices,
    window=14
).rsi()

# MACD
macd = ta.trend.MACD(close=close_prices)

df["MACD"] = macd.macd()

df["Tomorrow"] = close_prices.shift(-1)

df["Target"] = (df["Tomorrow"] > close_prices).astype(int)


# -----------------------------------
# CLEAN DATA
# -----------------------------------

df = df.dropna()


# -----------------------------------
# FEATURES + TARGET
# -----------------------------------

features = [
    "Return",
    "MA5",
    "MA10",
    "Volatility",
    "RSI",
    "MACD"
]

X = df[features]

y = df["Target"]


# -----------------------------------
# TRAIN TEST SPLIT
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    shuffle=False
)


# -----------------------------------
# TRAIN MODEL
# -----------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# -----------------------------------
# PREDICTIONS
# -----------------------------------

predictions = model.predict(X_test)


# -----------------------------------
# ACCURACY
# -----------------------------------

accuracy = accuracy_score(y_test, predictions)

print("\\nModel Accuracy:")
print(accuracy)


# -----------------------------------
# PREDICT LATEST DAY
# -----------------------------------

latest_data = X.tail(1)

prediction = model.predict(latest_data)[0]

latest_rsi = df["RSI"].iloc[-1]
latest_macd = df["MACD"].iloc[-1]

explanation = generate_explanation(
    prediction,
    latest_rsi,
    latest_macd
)

print("\\nAI Explanation:")
print(explanation)

# -----------------------------------
# SAVE TO DATABASE
# -----------------------------------

connection = sqlite3.connect("shadow_fund.db")

cursor = connection.cursor()

prediction_text = (
    "UP" if prediction == 1 else "DOWN"
)

confidence = model.predict_proba(latest_data)[0].max()

cursor.execute("""
INSERT INTO predictions (
    ticker,
    prediction,
    confidence,
    explanation
)
VALUES (?, ?, ?, ?)
""", (
    ticker,
    prediction_text,
    float(confidence),
    explanation
))

connection.commit()

connection.close()

print("\\nPrediction saved to database.")