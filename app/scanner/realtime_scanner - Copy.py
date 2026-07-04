from app.scanner.tick_processor import TickProcessor
from app.scanner.candle_manager import CandleManager
from app.scanner.strategy_engine import StrategyEngine


class RealtimeScanner:

    def __init__(self):

        self.candles = CandleManager()

        self.engine = StrategyEngine()

    def process_message(self, message):

        ticks = TickProcessor.extract(message)

        for tick in ticks:

            candle = self.candles.update(
                tick["instrument"],
                tick["price"],
                tick["time"]
            )

            if candle is None:
                continue

            below, above = self.engine.process_candle(
                tick["instrument"],
                candle
            )

            if below:

                print(f"SELL SIGNAL : {tick['instrument']}")

            elif above:

                print(f"BUY SIGNAL : {tick['instrument']}")
