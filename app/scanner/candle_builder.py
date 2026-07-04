from datetime import datetime


class CandleBuilder:

    def __init__(self):

        self.current_minute = None
        self.candle = None

    def update(self, price):

        now = datetime.now()

        minute = now.replace(second=0, microsecond=0)

        if self.current_minute is None:

            self.current_minute = minute

            self.candle = {
                "Open": price,
                "High": price,
                "Low": price,
                "Close": price
            }

            return None

        if minute != self.current_minute:

            completed = self.candle

            self.current_minute = minute

            self.candle = {
                "Open": price,
                "High": price,
                "Low": price,
                "Close": price
            }

            return completed

        self.candle["High"] = max(self.candle["High"], price)
        self.candle["Low"] = min(self.candle["Low"], price)
        self.candle["Close"] = price

        return None
