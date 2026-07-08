from datetime import date

from app.market.holidays import HolidayManager


tests = [

    date(2026, 1, 26),

    date(2026, 1, 27),

    date(2026, 7, 4),

    date(2026, 7, 6)

]

for d in tests:

    print()

    print(d)

    print("Holiday :", HolidayManager.is_holiday(d))

    print("Weekend :", HolidayManager.is_weekend(d))

    print("Trading :", HolidayManager.is_trading_day(d))
