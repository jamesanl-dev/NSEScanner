from datetime import datetime
import random
import time

from app.scanner.candle_manager import CandleManager

manager = CandleManager()

price = 1300

while True:

    price += random.uniform(-1, 1)

    candle = manager.update(
        "RELIANCE",
        round(price, 2),
        datetime.now()
    )

    if candle:

        print("\nCompleted Candle")

        print(candle)

    time.sleep(1)
