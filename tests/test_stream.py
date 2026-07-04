import time
import upstox_client
import json

from app.broker.token_manager import TokenManager
from app.scanner.realtime_scanner import RealtimeScanner

scanner = RealtimeScanner()

token = TokenManager.load()

configuration = upstox_client.Configuration()
configuration.access_token = token["access_token"]

api_client = upstox_client.ApiClient(configuration)

streamer = upstox_client.MarketDataStreamerV3(
    api_client=api_client,
    instrumentKeys=[
        "NSE_EQ|INE002A01018"   # RELIANCE
    ],
    mode="ltpc"
)


def on_open():
    print("✅ Connected")


def on_message(message):
    print("=" * 80)
    print(type(message))
    print(message)
    print("=" * 80)

    scanner.process_message(message)


def on_error(error):
    print("ERROR:", error)


def on_close():
    print("Disconnected")


streamer.on("open", on_open)
streamer.on("message", on_message)
streamer.on("error", on_error)
streamer.on("close", on_close)

streamer.connect()

while True:
    time.sleep(1)
