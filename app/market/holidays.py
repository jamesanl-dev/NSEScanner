from datetime import date


class HolidayManager:
    """
    NSE Trading Holiday Manager.

    Maintains the list of NSE holidays and provides helper
    methods to determine whether a given date is a trading day.
    """

    # -------------------------------------------------
    # NSE Holidays - 2026
    # Update this list once every year.
    # -------------------------------------------------

    HOLIDAYS = {
        date(2026, 1, 26),   # Republic Day
        date(2026, 2, 15),   # Mahashivratri
        date(2026, 3, 4),    # Holi
        date(2026, 3, 27),   # Good Friday
        date(2026, 4, 14),   # Dr. B.R. Ambedkar Jayanti
        date(2026, 5, 1),    # Maharashtra Day
        date(2026, 8, 15),   # Independence Day
        date(2026, 8, 27),   # Ganesh Chaturthi
        date(2026, 10, 2),   # Gandhi Jayanti
        date(2026, 11, 9),   # Diwali Laxmi Pujan
        date(2026, 11, 10),  # Diwali Balipratipada
        date(2026, 12, 25),  # Christmas
    }

    # -------------------------------------------------

    @classmethod
    def is_weekend(cls, day=None):
        """
        Returns True if Saturday or Sunday.
        """

        if day is None:
            day = date.today()

        return day.weekday() >= 5

    # -------------------------------------------------

    @classmethod
    def is_holiday(cls, day=None):
        """
        Returns True if NSE holiday.
        """

        if day is None:
            day = date.today()

        return day in cls.HOLIDAYS

    # -------------------------------------------------

    @classmethod
    def is_trading_day(cls, day=None):
        """
        Returns True if market is expected to trade.
        """

        if day is None:
            day = date.today()

        if cls.is_weekend(day):
            return False

        if cls.is_holiday(day):
            return False

        return True

    # -------------------------------------------------

    @classmethod
    def next_trading_day(cls, day=None):
        """
        Returns the next trading day.
        """

        from datetime import timedelta

        if day is None:
            day = date.today()

        current = day + timedelta(days=1)

        while not cls.is_trading_day(current):
            current += timedelta(days=1)

        return current