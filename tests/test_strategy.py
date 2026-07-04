from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator
from app.strategies.ema_strategy import EMAStrategy

md = MarketData()

df = md.get_intraday_data("RELIANCE.NS")
df = EMAIndicator.calculate(df, 9)

signal = EMAStrategy.close_crosses_below_ema(df)

print("Signal:", signal)