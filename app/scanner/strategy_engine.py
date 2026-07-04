import pandas as pd

from app.core.settings import EMA_PERIOD
from app.indicators.ema import EMAIndicator
from app.strategies.ema_strategy import EMAStrategy


class StrategyEngine:

    def __init__(self, history=None):

        if history is None:
            history = {}

        self.history = history

    def process_candle(self, symbol, candle):

        if symbol not in self.history:

            self.history[symbol] = pd.DataFrame(
                columns=["Open", "High", "Low", "Close"]
            )

        df = self.history[symbol]

        df.loc[len(df)] = [
            candle["Open"],
            candle["High"],
            candle["Low"],
            candle["Close"]
        ]

        df = df.tail(250).reset_index(drop=True)

        df = EMAIndicator.calculate(df, EMA_PERIOD)

        self.history[symbol] = df

        below = EMAStrategy.close_crosses_below_ema(df)
        above = EMAStrategy.close_crosses_above_ema(df)

        return below, above
