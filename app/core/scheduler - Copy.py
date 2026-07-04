import schedule
import time
from datetime import datetime

from app.scanner.scanner import Scanner
from app.core.logger import logger


class MarketScheduler:

    def __init__(self):
        self.scanner = Scanner()

    def run_scan(self):

        now = datetime.now()

        logger.info(f"Starting scheduled scan at {now.strftime('%H:%M:%S')}")

        self.scanner.scan()

        logger.info("Scheduled scan completed")

    def start(self):

        logger.info("Market Scheduler Started")

        schedule.every(1).minutes.do(self.run_scan)

        self.run_scan()

        while True:
            schedule.run_pending()
            time.sleep(1)
