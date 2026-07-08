# NSEScanner Architecture

## Overview

NSEScanner is a modular, event-driven stock market scanner for the National Stock Exchange (NSE). The application connects to the Upstox Market Data WebSocket, processes live market ticks, builds one-minute candles, evaluates technical trading strategies, and generates Telegram alerts when predefined conditions are met.

The architecture emphasizes:

* Separation of concerns
* Modular components
* Easy extensibility
* Fault tolerance
* Production-ready logging
* Automatic recovery from connection failures

---

# High-Level Architecture

```text
                          main.py
                             │
                             ▼
                  Startup.initialize()
                             │
      ┌──────────────────────┴──────────────────────┐
      │                                             │
      ▼                                             ▼
InstrumentService                         Historical Warm-up
      │                                             │
      └──────────────────────┬──────────────────────┘
                             ▼
                    RealtimeScanner
                             │
                    Upstox WebSocket
                             │
                             ▼
                     TickProcessor
                             │
                             ▼
                    CandleManager
                             │
                             ▼
                   StrategyEngine
                    │            │
             SELL Signal     RESET Signal
                    │            │
                    ▼            ▼
                 Database     Database
                    │
                    ▼
              Telegram Alerts
```

---

# Startup Sequence

When the application starts, the following sequence is executed:

1. Launch `main.py`.
2. Execute `Startup.initialize()`.
3. Download the latest Upstox Instrument Master.
4. Build the project watchlist.
5. Save instrument mappings into `data/instruments.csv`.
6. Download historical market data.
7. Warm up all strategy indicators.
8. Create the real-time scanner.
9. Connect to the Upstox WebSocket.
10. Begin processing live ticks.

---

# Runtime Flow

During market hours, the scanner operates continuously.

```text
Incoming Tick
      │
      ▼
TickProcessor
      │
      ▼
Normalized Tick
      │
      ▼
CandleManager
      │
      ├── Candle incomplete → Wait
      │
      ▼
Completed Candle
      │
      ▼
Strategy Engine
      │
      ├── SELL
      ├── RESET
      └── NO SIGNAL
```

---

# Component Responsibilities

## main.py

Application entry point.

Responsibilities:

* Start the application
* Initialize startup services
* Launch the real-time scanner

---

## startup.py

Coordinates startup initialization.

Responsibilities:

* Instrument download
* Watchlist creation
* Historical warm-up
* Dependency initialization

---

## InstrumentService

Responsible for maintaining instrument metadata.

Responsibilities:

* Download Upstox Instrument Master
* Filter watchlist symbols
* Store instrument mappings
* Keep instrument data current

Outputs:

```text
data/instruments.csv
```

---

## Historical Loader

Downloads historical candle data.

Responsibilities:

* Load previous candles
* Prepare EMA calculations
* Eliminate cold starts

Output:

```text
Historical DataFrame
```

---

## RealtimeScanner

Central coordinator of the application.

Responsibilities:

* Connect WebSocket
* Receive live messages
* Dispatch ticks
* Execute strategy pipeline
* Send alerts
* Reconnect automatically
* Maintain scanner health

This is the core orchestrator of NSEScanner.

---

## TickProcessor

Converts raw Upstox messages into a normalized format.

Input:

```text
WebSocket JSON
```

Output:

```python
{
    "instrument": "...",
    "price": 1234.50,
    "time": datetime(...)
}
```

Responsibilities:

* Ignore non-market messages
* Validate market data
* Normalize timestamps
* Produce clean tick objects

---

## CandleManager

Builds one-minute OHLC candles.

Responsibilities:

* Create new candles
* Update OHLC values
* Detect minute transitions
* Return completed candles

Output:

```python
{
    "Open": ...,
    "High": ...,
    "Low": ...,
    "Close": ...
}
```

---

## StrategyEngine

Evaluates completed candles.

Responsibilities:

* Maintain indicator state
* Calculate EMA values
* Detect trading signals
* Return BUY/SELL/RESET conditions

The strategy engine contains no networking or database logic.

---

## Database

Stores runtime application state.

Responsibilities:

* Prevent duplicate alerts
* Track active signals
* Persist scanner state

Current implementation:

* SQLite

Future options:

* PostgreSQL
* MySQL

---

## Telegram Bot

Notification service.

Responsibilities:

* Send alerts
* Format messages
* Handle Telegram API communication

Future enhancements:

* Rich message formatting
* Charts
* Inline buttons

---

## Watchdog

Monitors application health.

Responsibilities:

* Track last received tick
* Count received messages
* Monitor reconnects
* Detect stale WebSocket connections
* Trigger reconnection

---

# Data Flow

```text
WebSocket
    │
    ▼
TickProcessor
    │
    ▼
Tick
    │
    ▼
CandleManager
    │
    ▼
Completed Candle
    │
    ▼
Strategy Engine
    │
    ▼
Database
    │
    ▼
Telegram
```

---

# Error Handling

Current fault tolerance includes:

* Automatic WebSocket reconnect
* Structured exception logging
* Health monitoring
* Watchdog supervision
* Startup validation

Future improvements:

* Exponential backoff
* Circuit breaker
* Retry policies
* Failure metrics

---

# Logging Strategy

Logging is centralized through the project logger.

Important events include:

* Startup
* Instrument download
* Historical warm-up
* WebSocket connection
* Candle completion
* Strategy evaluation
* Alerts
* Reconnect attempts
* Watchdog status
* Errors

---

# Design Principles

The project follows these principles:

* Single Responsibility Principle
* Separation of Concerns
* Dependency Isolation
* Event-Driven Processing
* Fail-Fast Validation
* Modular Design

---

# Future Architecture

The architecture is designed to support future enhancements without major restructuring.

Planned additions include:

* Multiple strategy modules
* Plugin-based strategy framework
* Market-hours engine
* NSE holiday calendar
* Portfolio management
* Risk management
* Multi-timeframe analysis
* Backtesting engine
* Web dashboard
* REST API
* Prometheus metrics
* Docker deployment
* Cloud-native execution

---

# Architecture Summary

NSEScanner processes market data using a sequential pipeline:

1. Acquire market data.
2. Normalize incoming ticks.
3. Build one-minute candles.
4. Execute trading strategies.
5. Manage signal state.
6. Deliver alerts.
7. Monitor system health.
8. Recover automatically from failures.

This layered architecture keeps the project modular, testable, and maintainable while providing a solid foundation for future growth.
