from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator

md = MarketData()

df = md.get_intraday_data("RELIANCE.NS")

print("Columns:")
print(df.columns)

print("\nColumn Type:")
print(type(df.columns))

df = EMAIndicator.calculate(df, 9)

print("\nLast Row:")
print(df.iloc[-1])

print("\nClose value:")
print(df.iloc[-1]["Close"])

print(type(df.iloc[-1]["Close"]))