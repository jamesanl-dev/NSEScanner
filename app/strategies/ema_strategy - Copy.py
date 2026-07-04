import pandas as pd


class EMAStrategy:

    @staticmethod
    def close_crosses_below_ema(df: pd.DataFrame, period: int = 9) -> bool:
        """
        Returns True only when the latest candle crosses
        from above the EMA to below the EMA.
        """

        ema_col = f"EMA_{period}"

        if len(df) < 2:
            return False

        prev = df.iloc[-2]
        curr = df.iloc[-1]

        return (
            prev["Close"] >= prev[ema_col]
            and curr["Close"] < curr[ema_col]
        )