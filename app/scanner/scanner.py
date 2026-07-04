import pandas as pd

from app.data.market_data import MarketData
from app.indicators.ema import EMAIndicator
from app.strategies.ema_strategy import EMAStrategy
from app.alerts.telegram_bot import send_message
from app.database.db import Database
from app.core.logger import logger


class Scanner:

    def __init__(self):
        self.market = MarketData()
        self.db = Database()

    def scan(self):

        logger.info("Starting scan...")

        watchlist = pd.read_csv("data/watchlist.csv")

        for symbol in watchlist["Symbol"]:

            try:

                logger.info(f"Scanning {symbol}")

                # Download latest market data
                df = self.market.get_intraday_data(symbol)

                if df.empty:
                    logger.warning(f"{symbol}: No data received")
                    continue

                # Calculate EMA 9
                df = EMAIndicator.calculate(df, 9)

                # Check signals
                below = EMAStrategy.close_crosses_below_ema(df)
                above = EMAStrategy.close_crosses_above_ema(df)

                # Fresh SELL signal
                if below:

                    if not self.db.is_active(symbol):

                        message = (
                            "🔴 EMA 9 ALERT\n\n"
                            f"Stock: {symbol}\n"
                            "Signal: Close crossed below EMA 9"
                        )

                        send_message(message)

                        self.db.activate(symbol)

                        logger.info(f"Telegram alert sent for {symbol}")

                    else:

                        logger.info(f"{symbol}: Alert already active")

                # Reset when price crosses back above EMA
                elif above:

                    self.db.deactivate(symbol)

                    logger.info(f"{symbol}: Signal reset")

                else:

                    logger.info(f"{symbol}: No Signal")

            except Exception:

                logger.exception(f"Error while scanning {symbol}")

        logger.info("Scan completed.")


if __name__ == "__main__":

    scanner = Scanner()
    scanner.scan()
