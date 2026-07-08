# NSEScanner

**NSEScanner** is a real-time stock market scanner for the National Stock Exchange (NSE) of India built in Python. It streams live market data from Upstox WebSocket APIs, builds one-minute candles in real time, evaluates technical strategies, and delivers instant Telegram alerts when trading conditions are met.

The project is designed with a modular architecture so that new strategies, indicators, brokers, and alerting mechanisms can be added with minimal changes to the core system.

---

# Features

## Current Features (v0.1.0)

* Real-time market data using Upstox WebSocket V3
* Automatic download of the latest Upstox Instrument Master
* Dynamic watchlist generation
* Historical data warm-up before market scanning
* Real-time 1-minute candle construction
* EMA-based strategy engine
* Telegram alert integration
* SQLite database for signal state management
* Automatic WebSocket reconnect
* Health monitoring and watchdog
* Structured logging
* Modular project architecture

---

# Project Structure

```
NSEScanner/

app/
    alerts/
    bootstrap/
    broker/
    config/
    core/
    database/
    monitoring/
    scanner/
    services/
    strategy/
    utils/

data/
docs/
logs/
tests/
```

---

# Technology Stack

* Python 3.14+
* Upstox API V3
* Pandas
* SQLite
* Requests
* WebSocket Streaming
* Telegram Bot API

---

# Scanner Workflow

```
Upstox WebSocket
        │
        ▼
 Tick Processor
        │
        ▼
 Candle Manager
        │
        ▼
 Strategy Engine
        │
        ▼
 Database State
        │
        ▼
 Telegram Alerts
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/jamesanl-dev/NSEScanner.git
cd NSEScanner
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows:

```powershell
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Configuration

Configure the following before running the scanner:

* Upstox API credentials
* Access token
* Telegram Bot Token
* Telegram Chat ID

Configuration files are stored under the appropriate application modules.

---

# Running the Scanner

```bash
python main.py
```

During startup the scanner will:

1. Download the latest instrument master.
2. Build the watchlist.
3. Warm up historical candles.
4. Connect to the Upstox WebSocket.
5. Begin real-time scanning.
6. Generate Telegram alerts when strategy conditions are satisfied.

---

# Development Workflow

Development follows a Git-based sprint workflow.

* `main` contains stable, production-ready code.
* `develop` is used for active feature development.
* Every sprint ends with a Git tag and changelog update.

Example:

```bash
git checkout develop

# Develop features

git add .
git commit -m "Sprint 41: Market Hours module"
git push
```

---

# Roadmap

## Version 0.2.0

* Market hours engine
* NSE holiday calendar
* Runtime metrics
* Configuration validation
* Improved logging
* Token validation
* Production health monitoring

## Future Releases

* Multi-timeframe scanning
* Advanced strategy engine
* Rich Telegram alerts
* Web dashboard
* Backtesting framework
* Paper trading
* Portfolio management
* Strategy plug-in architecture

---

# Documentation

Detailed project documentation is available under the `docs/` directory.

* Architecture
* API Integration
* Database Design
* Sprint History
* Development Guide
* Roadmap
* Changelog

---

# License

This project is licensed under the MIT License.

---

# Author

James

Built as a production-grade NSE market scanner with a focus on reliability, modularity, and extensibility.
