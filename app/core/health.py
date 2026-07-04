import socket
import sqlite3
import pandas as pd

from app.config.settings import WATCHLIST
from app.core.market_time import MarketTime
from app.core.logger import logger
from app.config.settings import DATABASE_FILE


class HealthMonitor:

    @staticmethod
    def internet():

        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return "OK"
        except Exception:
            return "FAILED"

    @staticmethod
    def database():

        try:
            conn = sqlite3.connect(DATABASE_FILE)
            conn.close()
            return "OK"
        except Exception:
            return "FAILED"

    @staticmethod
    def watchlist():

        try:
            df = pd.read_csv(WATCHLIST)
            return len(df)
        except Exception:
            return 0

    @staticmethod
    def report():

        logger.info("=" * 55)
        logger.info("NSE SENTINEL HEALTH REPORT")
        logger.info("=" * 55)

        logger.info(f"Market Status    : {'OPEN' if MarketTime.is_market_open() else 'CLOSED'}")
        logger.info(f"Internet         : {HealthMonitor.internet()}")
        logger.info(f"Database         : {HealthMonitor.database()}")
        logger.info(f"Watchlist Loaded : {HealthMonitor.watchlist()} Stocks")

        logger.info("=" * 55)
