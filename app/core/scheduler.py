import schedule
import time

from app.scanner.scanner import Scanner
from app.core.logger import logger
from app.core.market_time import MarketTime
from app.config.settings import SCAN_INTERVAL
from app.core.health import HealthMonitor
from app.config.settings import HEALTH_CHECK_INTERVAL


class MarketScheduler:

    def __init__(self):
        self.scanner = Scanner()

    def run_scan(self):

        if MarketTime.is_market_open():

            logger.info("Market Open - Starting Scan")

            self.scanner.scan()

            logger.info("Scan Completed")

        else:

            logger.info("Market Closed")

    def start(self):

        logger.info("Scheduler Started")

        schedule.every(SCAN_INTERVAL).minutes.do(self.run_scan)
        schedule.every(HEALTH_CHECK_INTERVAL).minutes.do(HealthMonitor.report)

        # Run once immediately
        self.run_scan()
        HealthMonitor.report()

        while True:

            schedule.run_pending()

            time.sleep(1)
