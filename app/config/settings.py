from datetime import time

# ==========================
# Market Settings
# ==========================

MARKET_OPEN = time(9, 15)
MARKET_CLOSE = time(15, 30)

# ==========================
# Scanner Settings
# ==========================

SCAN_INTERVAL = 5          # minutes
EMA_PERIOD = 9

# ==========================
# Watchlists
# ==========================

WATCHLIST = "data/watchlist.csv"

# ==========================
# Database
# ==========================

DATABASE_FILE = "scanner.db"

# ==========================
# Logging
# ==========================

LOG_FOLDER = "logs"

# ==========================
# Telegram
# ==========================

ENABLE_TELEGRAM = True

# ==========================
# Health Monitor
# ==========================

HEALTH_CHECK_INTERVAL = 5
