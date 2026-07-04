class SignalState:

    def __init__(self):
        self.states = {}

    def is_active(self, symbol):
        return self.states.get(symbol, False)

    def activate(self, symbol):
        self.states[symbol] = True

    def deactivate(self, symbol):
        self.states[symbol] = False