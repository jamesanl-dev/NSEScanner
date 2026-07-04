import time
import upstox_client

from app.broker.token_manager import TokenManager
from app.scanner.realtime_scanner import RealtimeScanner

# Create scanner
scanner = RealtimeScanner()

# Load token
token = TokenManager.load()

configuration = upstox_client.Configuration()
configuration.access_token = token["access_token"]

api_client = upstox_client.ApiClient(configuration)

# Create streamer
streamer = upstox_client.MarketDataStreamerV3(
    api_client=api_client,
    instrumentKeys=["NSE_EQ|INE002A01018"],  # RELIANCE
    mode="ltpc"
)

# Event handlers
def on_open():
    print("✅ Connected to Upstox")

def on_message(message):
    scanner.process_message(message)

def on_error(error):
    print("❌ Error:", error)

def on_close():
    print("Disconnected")

# Register handlers
streamer.on("open", on_open)
streamer.on("message", on_message)
streamer.on("error", on_error)
streamer.on("close", on_close)

# Connect
streamer.connect()

# Keep alive
while True:
    time.sleep(1)
