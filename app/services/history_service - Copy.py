import pandas as pd

from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator


class HistoryService:

    def __init__(self):
        self.market = MarketData()

    def load_history(self, symbol):

        print(f"Loading history for {symbol}")

        df = self.market.get_intraday_data(symbol)

        if df.empty:
            return pd.DataFrame()

        df = EMAIndicator.calculate(df, 9)

        return df
