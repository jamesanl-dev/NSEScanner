from app.scanner.tick_processor import TickProcessor

sample = {

    "feeds": {

        "NSE_EQ|INE002A01018": {

            "ltpc": {

                "ltp": 1303.5,

                "ltt": "1782988193784"

            }

        }

    }

}

ticks = TickProcessor.extract(sample)

print(ticks)
