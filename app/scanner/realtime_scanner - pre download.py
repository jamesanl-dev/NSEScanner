import threading
import time

import upstox_client

from app.alerts.telegram_bot import send_message
from app.broker.token_manager import TokenManager
from app.core.logger import logger
from app.database.db import Database
from app.monitoring.watchdog import Watchdog
from app.scanner.candle_manager import CandleManager
from app.scanner.strategy_engine import StrategyEngine
from app.scanner.tick_processor import TickProcessor
from app.utils.instrument_loader import InstrumentLoader


class RealtimeScanner:

    RECONNECT_DELAY = 5
    WATCHDOG_INTERVAL = 30
    WATCHDOG_TIMEOUT = 120

    def __init__(self, history=None):

        self.candle_manager = CandleManager()
        self.strategy_engine = StrategyEngine(history)
        self.db = Database()

        self.watchdog = Watchdog()

        self.streamer = None
        self.running = True
        self.connected = False

    # -------------------------------------------------
    # Process Market Data
    # -------------------------------------------------

    def process_message(self, message):

        self.watchdog.heartbeat()

        ticks = TickProcessor.extract(message)

        if not ticks:
            return

        for tick in ticks:

            symbol = tick["instrument"]
            price = tick["price"]
            tick_time = tick["time"]

            candle = self.candle_manager.update(
                symbol,
                price,
                tick_time
            )

            if candle is None:
                continue

            logger.info(
                f"{symbol} Candle Completed : {candle}"
            )

            below, above = self.strategy_engine.process_candle(
                symbol,
                candle
            )

            # SELL SIGNAL

            if below:

                if not self.db.is_active(symbol):

                    alert = (
                        "EMA 9 SELL SIGNAL\n\n"
                        f"Instrument : {symbol}\n"
                        f"Close : {candle['Close']:.2f}"
                    )

                    send_message(alert)

                    self.db.activate(symbol)

                    logger.info(
                        f"SELL Alert Sent : {symbol}"
                    )

                else:

                    logger.info(
                        f"{symbol} SELL already active"
                    )

            # RESET SIGNAL

            elif above:

                if self.db.is_active(symbol):

                    self.db.deactivate(symbol)

                    logger.info(
                        f"{symbol} Reset"
                    )

            else:

                logger.info(
                    f"{symbol} No Signal"
                )

    # -------------------------------------------------
    # WebSocket Callbacks
    # -------------------------------------------------

    def on_open(self, *args):

        self.connected = True

        logger.info(
            "Connected to Upstox WebSocket"
        )

    def on_close(self, *args):

        self.connected = False

        logger.warning(
            f"WebSocket Closed : {args}"
        )

    def on_error(self, *args):

        logger.error(
            f"WebSocket Error : {args}"
        )

    # -------------------------------------------------
    # Create Stream
    # -------------------------------------------------

    def connect_stream(self):

        token = TokenManager.load()

        if token is None:

            raise RuntimeError(
                "Access token not found.\n"
                "Run:\n"
                "python -m scripts.get_access_token"
            )

        configuration = upstox_client.Configuration()
        configuration.access_token = token["access_token"]

        api_client = upstox_client.ApiClient(configuration)

        instrument_keys = InstrumentLoader.load()

        logger.info(
            f"Subscribing to {len(instrument_keys)} instruments..."
        )

        streamer = upstox_client.MarketDataStreamerV3(
            api_client=api_client,
            instrumentKeys=instrument_keys,
            mode="ltpc"
        )

        streamer.on("open", self.on_open)
        streamer.on("message", self.process_message)
        streamer.on("error", self.on_error)
        streamer.on("close", self.on_close)

        return streamer

    # -------------------------------------------------
    # Health Monitor
    # -------------------------------------------------

    def log_health(self):

        status = self.watchdog.status()

        last_tick = status["last_tick_seconds"]

        if last_tick is None:
            last_tick = "N/A"
        else:
            last_tick = f"{last_tick:.1f}s"

        logger.info("========== SCANNER HEALTH ==========")
        logger.info(
            f"Ticks Received : {status['tick_count']}"
        )
        logger.info(
            f"Reconnects    : {status['reconnect_count']}"
        )
        logger.info(
            f"Last Tick Ago : {last_tick}"
        )

    # -------------------------------------------------
    # Watchdog
    # -------------------------------------------------

    def watchdog_loop(self):

        while self.running:

            time.sleep(self.WATCHDOG_INTERVAL)

            self.log_health()

            if self.watchdog.is_stale(
                self.WATCHDOG_TIMEOUT
            ):

                logger.warning(
                    "No ticks received. Restarting websocket..."
                )

                try:

                    if self.streamer:
                        self.streamer.disconnect()

                except Exception:
                    pass

                self.connected = False

    # -------------------------------------------------
    # Start Scanner
    # -------------------------------------------------

    def start(self):

        while self.running:

            try:

                self.watchdog.reconnect()

                self.streamer = self.connect_stream()

                logger.info(
                    "Connecting to Upstox..."
                )
                
                self.connected = False

                self.streamer.connect()
  
                # Wait until websocket opens
                while not self.connected:

                 time.sleep(0.1)

                threading.Thread(
                    target=self.watchdog_loop,
                    daemon=True
                ).start()

                while self.connected:

                    time.sleep(1)

                logger.warning(
                    "WebSocket disconnected."
                )

                raise ConnectionError(
                    "WebSocket closed."
                )

            except KeyboardInterrupt:

                logger.info(
                    "Scanner stopped by user."
                )

                self.running = False

                break

            except Exception as e:

                logger.exception(e)

                logger.info(
                    f"Reconnecting in {self.RECONNECT_DELAY} seconds..."
                )

                time.sleep(
                    self.RECONNECT_DELAY
                )
