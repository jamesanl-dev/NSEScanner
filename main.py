from app.bootstrap.startup import Startup
from app.scanner.realtime_scanner import RealtimeScanner
from app.core.logger import logger
from app.market.scheduler import MarketScheduler


def main():

    logger.info("=" * 60)
    logger.info("NSE SENTINEL STARTING...")
    logger.info("=" * 60)

    scheduler = MarketScheduler()

    while True:

        scheduler.wait_for_market()

        startup = Startup()
        history = startup.initialize()

        scanner = RealtimeScanner(history)
        scanner.start()

        scheduler.market_open_loop()


if __name__ == "__main__":
    main()
