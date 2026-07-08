from datetime import datetime, time, timedelta
from app.market.holidays import HolidayManager
#from app.config.settings import settings
from app.config.settings import MARKET_OPEN, MARKET_CLOSE


class MarketHours:
    """
    Handles NSE market timings.

    Normal Trading Session
        Open  : 09:15
        Close : 15:30

    Pre-open exists but the scanner intentionally
    starts at the beginning of regular trading.
    """

    MARKET_OPEN = time(9, 15)
    MARKET_CLOSE = time(15, 30)

    # -------------------------------------------------

    @classmethod
    def now(cls):
        return datetime.now()

    # -------------------------------------------------

    @classmethod
    def today(cls):
        return cls.now().date()

    # -------------------------------------------------

    @classmethod
    def is_trading_day(cls):
        return HolidayManager.is_trading_day(cls.today())

    # -------------------------------------------------

    @classmethod
    def market_open_datetime(cls):
        return datetime.combine(
            cls.today(),
            cls.MARKET_OPEN
        )

    # -------------------------------------------------

    @classmethod
    def market_close_datetime(cls):
        return datetime.combine(
            cls.today(),
            cls.MARKET_CLOSE
        )

    # -------------------------------------------------

    @classmethod
    def is_before_market(cls):
        """
        Before 09:15 AM.
        """

        if not cls.is_trading_day():
            return False

        return cls.now() < cls.market_open_datetime()

    # -------------------------------------------------

    @classmethod
    def is_market_open(cls):
        """
        Returns True only during
        09:15 AM -> 03:30 PM.
        """

        if not cls.is_trading_day():
            return False

        now = cls.now()

        return (
            cls.market_open_datetime()
            <= now <
            cls.market_close_datetime()
        )

    # -------------------------------------------------

    @classmethod
    def is_after_market(cls):
        """
        After market close.
        """

        if not cls.is_trading_day():
            return True

        return cls.now() >= cls.market_close_datetime()

    # -------------------------------------------------

    @classmethod
    def seconds_until_open(cls):
        """
        Seconds until the next market open.
        """

        now = cls.now()

        # Trading day but before market opens
        if cls.is_trading_day() and cls.is_before_market():

            delta = cls.market_open_datetime() - now

            return max(
                0,
                int(delta.total_seconds())
            )

        # Find next trading day

        next_day = HolidayManager.next_trading_day(
            cls.today()
        )

        next_open = datetime.combine(
            next_day,
            cls.MARKET_OPEN
        )

        delta = next_open - now

        return max(
            0,
            int(delta.total_seconds())
        )

    # -------------------------------------------------

    @classmethod
    def seconds_until_close(cls):
        """
        Seconds remaining in today's
        trading session.
        """

        if not cls.is_market_open():
            return 0

        delta = cls.market_close_datetime() - cls.now()

        return max(
            0,
            int(delta.total_seconds())
        )

    # -------------------------------------------------

    @classmethod
    def next_market_open(cls):
        """
        Returns datetime of next market open.
        """

        if cls.is_trading_day() and cls.is_before_market():
            return cls.market_open_datetime()

        next_day = HolidayManager.next_trading_day(
            cls.today()
        )

        return datetime.combine(
            next_day,
            cls.MARKET_OPEN
        )

    # -------------------------------------------------

    @classmethod
    def current_session(cls):
        """
        Human-readable market status.
        """

        if not cls.is_trading_day():
            return "HOLIDAY"

        if cls.is_before_market():
            return "PRE_MARKET"

        if cls.is_market_open():
            return "MARKET_OPEN"

        return "MARKET_CLOSED"

    # -------------------------------------------------

    @classmethod
    def summary(cls):
        """
        Useful for logging.
        """

        return {
            "session": cls.current_session(),
            "trading_day": cls.is_trading_day(),
            "market_open": cls.is_market_open(),
            "seconds_until_open": cls.seconds_until_open(),
            "seconds_until_close": cls.seconds_until_close(),
            "next_open": cls.next_market_open(),
        }
