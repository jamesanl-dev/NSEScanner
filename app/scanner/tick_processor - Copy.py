from datetime import datetime


class TickProcessor:

    @staticmethod
    def extract(message):

        if "feeds" not in message:
            return []

        ticks = []

        for instrument, feed in message["feeds"].items():

            if "ltpc" not in feed:
                continue

            data = feed["ltpc"]

            ticks.append({

                "instrument": instrument,

                "price": float(data["ltp"]),

                "time": datetime.fromtimestamp(
                    int(data["ltt"]) / 1000
                )

            })

        return ticks
