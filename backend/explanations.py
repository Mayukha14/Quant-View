def generate_explanation(prediction, rsi, macd):

    reasons = []

    # RSI logic
    if rsi > 70:
        reasons.append(
            "RSI indicates the stock may be overbought"
        )

    elif rsi < 30:
        reasons.append(
            "RSI indicates the stock may be oversold"
        )

    else:
        reasons.append(
            "RSI shows neutral momentum"
        )

    # MACD logic
    if macd > 0:
        reasons.append(
            "MACD suggests bullish momentum"
        )

    else:
        reasons.append(
            "MACD suggests bearish momentum"
        )

    # Final prediction explanation
    if prediction == 1:

        action = (
            "Model predicts possible upward movement."
        )

    else:

        action = (
            "Model predicts possible downward movement."
        )

    # Combine explanation
    explanation = (
        action + " " + ". ".join(reasons)
    )

    return explanation