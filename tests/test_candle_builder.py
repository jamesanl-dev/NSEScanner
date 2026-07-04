import random
import time

from app.scanner.candle_builder import CandleBuilder

builder = CandleBuilder()

price = 1300

while True:

    price += random.uniform(-1, 1)

    candle = builder.update(round(price, 2))

    if candle:

        print(candle)

    time.sleep(1)
