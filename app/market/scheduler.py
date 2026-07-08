import time

from app.market.market_hours import MarketHours
from app.core.logger import logger


class MarketScheduler:

    @staticmethod
    def wait_for_market():

        while not MarketHours.is_market_open():

            seconds = MarketHours.seconds_until_open()
            hours = seconds // 3600
            minutes = (seconds % 3600) // 60

            logger.info(
                f"Market closed. Sleeping {hours}h {minutes}m..."
            )

            time.sleep(min(seconds, 60))

        logger.info("Market is OPEN.")

    @staticmethod
    def market_open_loop():

        while MarketHours.is_market_open():
            time.sleep(30)

        logger.info("Market has CLOSED.")
