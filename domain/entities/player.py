class Player:
    def __init__(self, name: str = "Player", symbol: str = 'X'):
        if symbol not in ('X', 'O'):
            raise ValueError("Symbol must be 'X' or 'O'")
        self._name = name
        self._symbol = symbol

    @property
    def name(self):
        return self._name

    @property
    def symbol(self):
        return self._symbol