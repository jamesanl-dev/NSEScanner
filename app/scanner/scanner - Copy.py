import pandas as pd

from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator
from app.strategies.ema_strategy import EMAStrategy


class Scanner:

    def __init__(self):
        self.market = MarketData()

    def scan(self):

        watchlist = pd.read_csv("data/watchlist.csv")

        for symbol in watchlist["Symbol"]:

            try:

                df = self.market.get_intraday_data(symbol)

                if df.empty:
                    print(f"{symbol} : No Data")
                    continue

                df = EMAIndicator.calculate(df, 9)

                signal = EMAStrategy.close_crosses_below_ema(df)

                if signal:
                    print(f"🔴 {symbol} : CLOSE CROSSED BELOW EMA 9")

                else:
                    print(f"🟢 {symbol} : No Signal")

            except Exception as e:
                print(f"{symbol} : ERROR -> {e}")


if __name__ == "__main__":

    scanner = Scanner()

    scanner.scan()