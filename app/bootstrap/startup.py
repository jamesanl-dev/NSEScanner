from app.core.logger import logger
from app.data.market_data import MarketData
from app.services.history_service import HistoryService
from app.services.instrument_service import InstrumentService


class Startup:

    def __init__(self):

        self.market = MarketData()
        self.history = HistoryService()

    def initialize(self):

        logger.info("=" * 10 + " STARTUP " + "=" * 10)

        # ---------------------------------------
        # Build latest instrument file
        # ---------------------------------------

        InstrumentService().build_watchlist()

        # ---------------------------------------
        # Warm-up historical candles
        # ---------------------------------------

        history = {}

        for symbol in InstrumentService.WATCHLIST:

            logger.info(f"Warming up {symbol}.NS")

            history[f"{symbol}.NS"] = self.history.warmup(f"{symbol}.NS")

        logger.info("Warm-up completed.")

        return history
