import pandas as pd
import yfinance as yf


class MarketData:

    def get_intraday_data(self, symbol, period="2d", interval="30m"):

        df = yf.download(
            tickers=symbol,
            period=period,
            interval=interval,
            progress=False,
            auto_adjust=True
        )

        # Flatten MultiIndex columns
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        return df

if __name__ == "__main__":

    md = MarketData()

    df = md.get_intraday_data("IOLCP.NS")
    

    print(df.tail())