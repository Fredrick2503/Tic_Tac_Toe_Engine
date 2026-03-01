class WinChecker:

    WINNING_COMBINATIONS = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    @staticmethod
    def check(board):
        cells = board.get_cells()

        for a, b, c in WinChecker.WINNING_COMBINATIONS:
            if cells[a] == cells[b] == cells[c] != ' ':
                return cells[a]

        return None