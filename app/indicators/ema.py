import pandas as pd


class EMAIndicator:

    @staticmethod
    def calculate(df: pd.DataFrame, period: int = 9):
        """
        Calculates Exponential Moving Average (EMA)
        """

        df = df.copy()

        df[f'EMA_{period}'] = df['Close'].ewm(
            span=period,
            adjust=False
        ).mean()

        return df


if __name__ == "__main__":

    import yfinance as yf

    df = yf.download(
        "IOLCP.NS",
        period="2d",
        interval="1m",
        progress=False,
        auto_adjust=True
    )

    df = EMAIndicator.calculate(df, 9)

    print(df[['Close', 'EMA_9']].tail(10))