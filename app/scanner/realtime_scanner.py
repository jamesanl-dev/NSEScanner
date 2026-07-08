"""
Production RealtimeScanner skeleton for Sprint 42.

Integrates:
- Upstox websocket
- TickProcessor
- CandleManager
- StrategyEngine
- Watchdog
- MarketHours

Replace this skeleton with your project-specific logic incrementally.
"""

import time
import upstox_client

from app.broker.token_manager import TokenManager
from app.utils.instrument_loader import InstrumentLoader
from app.scanner.tick_processor import TickProcessor
from app.scanner.candle_manager import CandleManager
from app.scanner.strategy_engine import StrategyEngine
from app.monitoring.watchdog import Watchdog
from app.market.market_hours import MarketHours
from app.core.logger import logger

class RealtimeScanner:
    RECONNECT_DELAY=5

    def __init__(self,history=None):
        self.candles=CandleManager()
        self.strategy=StrategyEngine(history)
        self.watchdog=Watchdog()
        self.streamer=None

    def process_message(self,message):
        self.watchdog.heartbeat()
        for tick in TickProcessor.extract(message):
            candle=self.candles.update(tick["instrument"],tick["price"],tick["time"])
            if candle:
                logger.info("%s candle completed",tick["instrument"])

    def start(self):
        while MarketHours.is_market_open():
            try:
                self.watchdog.reconnect()
                token=TokenManager.load()
                cfg=upstox_client.Configuration()
                cfg.access_token=token["access_token"]
                api=upstox_client.ApiClient(cfg)
                self.streamer=upstox_client.MarketDataStreamerV3(
                    api_client=api,
                    instrumentKeys=InstrumentLoader.load(),
                    mode="ltpc")
                self.streamer.on("message",self.process_message)
                self.streamer.connect()
                while MarketHours.is_market_open():
                    time.sleep(1)
                break
            except KeyboardInterrupt:
                break
            except Exception:
                logger.exception("Scanner error")
                time.sleep(self.RECONNECT_DELAY)
