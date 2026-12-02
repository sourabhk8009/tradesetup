def calculate_orb(candles):
    """
    candles:
    [
        {
            "high": 100,
            "low": 95
        }
    ]
    """

    orb_high = max(c["high"] for c in candles)
    orb_low = min(c["low"] for c in candles)

    orb_mid = (orb_high + orb_low) / 2

    return {
        "high": orb_high,
        "low": orb_low,
        "mid": round(orb_mid, 2)
    }


def is_orb_breakout(
    current_close,
    orb_high,
    volume,
    average_volume,
    vwap
):
    if current_close <= orb_high:
        return False

    if volume < average_volume * 1.5:
        return False

    if current_close < vwap:
        return False

    return True
