def calculate_campaign_score(sentiment, clicks, spend):
    """Calculates the performance score of a marketing campaign."""
    sentiment_map = {
        "POSITIVE": 50,
        "NEUTRAL": 10,
        "NEGATIVE": -20
    }

    base_score = sentiment_map.get(sentiment, 0)

    efficiency_bonus = 0
    if spend > 0:
        efficiency_bonus = (clicks / spend) * 5
    elif clicks > 0:
        efficiency_bonus = clicks * 2

    return round(base_score + efficiency_bonus, 2)