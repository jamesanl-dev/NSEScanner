from app.market.market_hours import MarketHours

print()

print("Current Time")
print(MarketHours.now())

print()

print("Weekday")
print(MarketHours.is_weekday())

print()

print("Market Open")
print(MarketHours.is_market_open())

print()

print("Seconds Until Open")
print(MarketHours.seconds_until_open())

print()

print("Seconds Until Close")
print(MarketHours.seconds_until_close())

print()

print("Next Open")
print(MarketHours.next_market_open())
