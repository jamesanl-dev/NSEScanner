from app.strategies.ema_strategy import EMAStrategy


class StrategyManager:

    def evaluate(self, dataframe):

        return {
            "ema_below": EMAStrategy.close_crosses_below_ema(dataframe),
            "ema_above": EMAStrategy.close_crosses_above_ema(dataframe)
        }
