import pandas as pd


class EMAStrategy:

    @staticmethod
    def close_crosses_below_ema(df: pd.DataFrame, period=9):

        ema_col = f"EMA_{period}"

        if len(df) < 2:
            return False

        previous_close = df["Close"].iloc[-2]
        current_close = df["Close"].iloc[-1]

        previous_ema = df[ema_col].iloc[-2]
        current_ema = df[ema_col].iloc[-1]

        return (
            previous_close >= previous_ema
            and current_close < current_ema
        )

    @staticmethod
    def close_crosses_above_ema(df: pd.DataFrame, period=9):

        ema_col = f"EMA_{period}"

        if len(df) < 2:
            return False

        previous_close = df["Close"].iloc[-2]
        current_close = df["Close"].iloc[-1]

        previous_ema = df[ema_col].iloc[-2]
        current_ema = df[ema_col].iloc[-1]

        return (
            previous_close <= previous_ema
            and current_close > current_ema
        )