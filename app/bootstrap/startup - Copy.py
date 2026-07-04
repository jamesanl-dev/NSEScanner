import pandas as pd

from app.services.history_service import HistoryService
from app.core.settings import WATCHLIST_FILE
from app.core.logger import logger


class Startup:

    def __init__(self):

        self.history = HistoryService()

    def initialize(self):

        logger.info("========== STARTUP ==========")

        watchlist = pd.read_csv(WATCHLIST_FILE)

        history = {}

        for symbol in watchlist["Symbol"]:

            logger.info(f"Warming up {symbol}")

            history[symbol] = self.history.warmup(symbol)

        logger.info("Warm-up completed.")

        return history
