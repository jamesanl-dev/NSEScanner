from datetime import datetime
from app.config.settings import MARKET_OPEN, MARKET_CLOSE


class MarketTime:

    @staticmethod
    def is_market_open():

        now = datetime.now()

        # Saturday = 5, Sunday = 6
        if now.weekday() >= 5:
            return False

        current_time = now.time()

        return MARKET_OPEN <= current_time <= MARKET_CLOSE
