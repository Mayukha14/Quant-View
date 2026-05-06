import yfinance as yf


tickers = [
    "AAPL",
    "TSLA",
    "NVDA",
    "MSFT"
]


def fetch_stock_data():

    stock_data = []

    for ticker in tickers:

        try:

            stock = yf.Ticker(ticker)

            history = stock.history(period="1mo")

            latest_price = None

            if not history.empty:

                close_prices = history["Close"].tolist()

                latest_price = round(
                    float(close_prices[-1]),
                    2
                )

            stock_data.append({
                "ticker": ticker,
                "name": f"{ticker} Corporation",
                "price": latest_price,
                "sector": "Technology"
            })

        except Exception as e:

            print(f"FAILED {ticker}: {e}")

            stock_data.append({
                "ticker": ticker,
                "name": "Data Error",
                "price": 0,
                "sector": "Unknown"
            })

    return stock_data