from config.settings import CAPITAL, RISK_PER_TRADE


def calculate_position(entry_price: float, stop_price: float):
    risk_per_share = abs(entry_price - stop_price)

    if risk_per_share == 0:
        return None

    quantity = int(RISK_PER_TRADE / risk_per_share)

    capital_required = quantity * entry_price

    return {
        "entry": entry_price,
        "stop": stop_price,
        "risk_per_share": round(risk_per_share, 2),
        "quantity": quantity,
        "capital_required": round(capital_required, 2),
        "can_trade": capital_required <= CAPITAL,
    }


def calculate_target(entry_price, stop_price):
    risk = entry_price - stop_price
    return round(entry_price + (risk * 2), 2)
