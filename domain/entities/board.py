class Board:
    def __init__(self, cells=None):
        if cells:
            if len(cells) != 9:
                raise ValueError("Board must have 9 cells.")
            self._cells = cells.copy()
        else:
            self._cells = [' '] * 9

    def get_cells(self):
        return self._cells.copy()

    def place_mark(self, index: int, symbol: str):
        if index < 0 or index > 8:
            raise ValueError("Invalid cell index.")

        if self._cells[index] != ' ':
            raise ValueError("Cell already occupied.")

        new_cells = self._cells.copy()
        new_cells[index] = symbol
        return Board(new_cells)

    def is_full(self):
        return ' ' not in self._cells