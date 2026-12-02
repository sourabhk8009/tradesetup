from models.trade_plan import create_trade_plan

trade = create_trade_plan(
    symbol="BEL",
    entry=284.50,
    stop=281.50
)

print(trade)
