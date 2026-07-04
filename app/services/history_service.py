from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator
from app.core.settings import EMA_PERIOD


class HistoryService:

    def __init__(self):
        self.market = MarketData()

    def warmup(self, symbol):

        df = self.market.get_intraday_data(symbol)

        if df.empty:
            return df

        df = EMAIndicator.calculate(df, EMA_PERIOD)

        return df
