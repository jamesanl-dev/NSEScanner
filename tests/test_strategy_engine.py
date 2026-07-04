from app.scanner.strategy_engine import StrategyEngine

engine = StrategyEngine()

prices = [

1300,
1301,
1302,
1304,
1305,
1306,
1308,
1307,
1306,
1305,
1304,
1303,
1302,
1301,
1300,
1299

]

for p in prices:

    candle = {
        "Open": p,
        "High": p,
        "Low": p,
        "Close": p
    }

    below, above = engine.process_candle("RELIANCE", candle)

    print(
        p,
        below,
        above
    )
