from app.bootstrap.startup import Startup
from app.scanner.realtime_scanner import RealtimeScanner
from app.core.logger import logger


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
