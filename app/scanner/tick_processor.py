from datetime import datetime


class TickProcessor:

    @staticmethod
    def extract(message):

        if not isinstance(message, dict):
            return []

        feeds = message.get("feeds")
        if not feeds:
            return []

        ticks = []

        for instrument, feed in feeds.items():

            ltpc = feed.get("ltpc")
            if not ltpc:
                continue

            ltp = ltpc.get("ltp")
            ltt = ltpc.get("ltt")

            if ltp is None or ltt is None:
                continue

            ticks.append({
                "instrument": instrument,
                "price": float(ltp),
                "time": datetime.fromtimestamp(int(ltt) / 1000)
            })

        return ticks
