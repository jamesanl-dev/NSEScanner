import pandas as pd


class InstrumentLoader:

    @staticmethod
    def load():

        df = pd.read_csv("data/instruments.csv")

        return df["InstrumentKey"].tolist()
