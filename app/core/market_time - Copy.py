from datetime import datetime, time

MARKET_OPEN = time(9, 15)
MARKET_CLOSE = time(15, 30)


def is_market_open():

    now = datetime.now().time()

    return MARKET_OPEN <= now <= MARKET_CLOSE
