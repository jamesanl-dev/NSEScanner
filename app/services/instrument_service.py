import io

import pandas as pd
import requests

from app.core.logger import logger


class InstrumentService:

    MASTER_URL = (
        "https://assets.upstox.com/market-quote/instruments/exchange/NSE.json.gz"
    )

    OUTPUT_FILE = "data/instruments.csv"

    WATCHLIST = [
        "RELIANCE",
        "TCS",
        "INFY",
        "HDFCBANK",
        "ICICIBANK",
        "SBIN",
        "LT",
        "AXISBANK",
        "BHARTIARTL",
        "ITC",
        "IOLCP",
        "IEX",
        "NIVABUPA",
    ]

    def download(self):

        logger.info("Downloading Upstox Instrument Master...")

        response = requests.get(
            self.MASTER_URL,
            timeout=60
        )

        response.raise_for_status()

        buffer = io.BytesIO(response.content)

        df = pd.read_json(
            buffer,
            compression="gzip"
        )

        logger.info(
            f"Downloaded {len(df)} instruments."
        )

        return df

    def build_watchlist(self):

        df = self.download()

        required_columns = [
            "segment",
            "trading_symbol",
            "instrument_key",
        ]

        missing = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing:
            raise RuntimeError(
                f"Missing required columns: {missing}"
            )

        # Keep only NSE Equity instruments
        df = df[df["segment"] == "NSE_EQ"]

        # Keep only our watchlist
        df = df[df["trading_symbol"].isin(self.WATCHLIST)]

        # Build final scanner file
        result = pd.DataFrame(
            {
                "Symbol": df["trading_symbol"] + ".NS",
                "InstrumentKey": df["instrument_key"],
            }
        )

        result = result.sort_values("Symbol")

        result.to_csv(
            self.OUTPUT_FILE,
            index=False
        )

        logger.info(
            f"Saved {len(result)} instruments to {self.OUTPUT_FILE}"
        )

        return result
