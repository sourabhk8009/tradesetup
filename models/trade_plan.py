from risk.risk_manager import (
    calculate_position,
    calculate_target
)


def create_trade_plan(
    symbol,
    entry,
    stop
):
    position = calculate_position(
        entry,
        stop
    )

    if not position:
        return None

    target = calculate_target(
        entry,
        stop
    )

    return {
        "symbol": symbol,
        "entry": entry,
        "stop": stop,
        "target": target,
        "quantity": position["quantity"],
        "capital_required":
            position["capital_required"],
        "eligible":
            position["can_trade"]
    }
