from datetime import datetime


class CandleManager:

    def __init__(self):

        self.candles = {}

    def update(self, symbol, price, tick_time):

        minute = tick_time.replace(second=0, microsecond=0)

        if symbol not in self.candles:

            self.candles[symbol] = {
                "minute": minute,
                "Open": price,
                "High": price,
                "Low": price,
                "Close": price
            }

            return None

        candle = self.candles[symbol]

        if candle["minute"] != minute:

            completed = candle.copy()

            self.candles[symbol] = {
                "minute": minute,
                "Open": price,
                "High": price,
                "Low": price,
                "Close": price
            }

            return completed

        candle["High"] = max(candle["High"], price)
        candle["Low"] = min(candle["Low"], price)
        candle["Close"] = price

        return None
