stocks = [

    {
        "ticker": "AAPL",
        "momentum": 80,
        "risk": 30,
        "news": 70,
        "volatility": 40
    },

    {
        "ticker": "TSLA",
        "momentum": 95,
        "risk": 80,
        "news": 90,
        "volatility": 85
    },

    {
        "ticker": "NVDA",
        "momentum": 98,
        "risk": 60,
        "news": 95,
        "volatility": 70
    }

]


def calculate_score(stock):

    score = (
        stock["momentum"] * 0.4 +
        stock["news"] * 0.3 -
        stock["risk"] * 0.2 -
        stock["volatility"] * 0.1
    )

    return round(score, 2)


for stock in stocks:

    stock["final_score"] = calculate_score(stock)


ranked = sorted(
    stocks,
    key=lambda x: x["final_score"],
    reverse=True
)


for stock in ranked:

    print(
        stock["ticker"],
        stock["final_score"]
    )