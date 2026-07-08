from app.bootstrap.startup import Startup
from app.scanner.realtime_scanner import RealtimeScanner
from app.core.logger import logger
from app.market.scheduler import MarketScheduler

scheduler = MarketScheduler()

while True:

    scheduler.wait_for_market()

    startup = Startup()

    history = startup.initialize()

    scanner = RealtimeScanner(history)

    scanner.start()

    scheduler.market_open_loop()


def main():

    logger.info("=" * 60)
    logger.info("NSE SENTINEL STARTING...")
    logger.info("=" * 60)

    # Warm up all symbols
    startup = Startup()
    history = startup.initialize()

    # Create scanner
    scanner = RealtimeScanner(history)

    # Start streaming
    scanner.start()


if __name__ == "__main__":
    main()
