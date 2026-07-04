from datetime import datetime


class CandleManager:

    def __init__(self):

        self.candles = {}

    def update(self, symbol, price, tick_time):

        minute = tick_time.replace(second=0, microsecond=0)

        # ----------------------------------------
        # First tick for this symbol
        # ----------------------------------------

        if symbol not in self.candles:

            self.candles[symbol] = {
                "minute": minute,
                "Open": price,
                "High": price,
                "Low": price,
                "Close": price
            }

            return None

        current = self.candles[symbol]

        # ----------------------------------------
        # Same minute -> Update candle
        # ----------------------------------------

        if current["minute"] == minute:

            current["High"] = max(current["High"], price)
            current["Low"] = min(current["Low"], price)
            current["Close"] = price

            return None

        # ----------------------------------------
        # Minute changed -> Return completed candle
        # ----------------------------------------

        completed = {
            "Time": current["minute"],
            "Open": current["Open"],
            "High": current["High"],
            "Low": current["Low"],
            "Close": current["Close"]
        }

        # Start new candle

        self.candles[symbol] = {
            "minute": minute,
            "Open": price,
            "High": price,
            "Low": price,
            "Close": price
        }

        return completed
