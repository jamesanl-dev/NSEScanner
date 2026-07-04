from app.bootstrap.startup import Startup

startup = Startup()

history = startup.initialize()

print()

print("Loaded Symbols:")

for symbol in history.keys():

    print(symbol, len(history[symbol]))
