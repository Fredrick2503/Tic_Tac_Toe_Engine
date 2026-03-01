from domain.rules.win_checker import WinChecker
from domain.services.move_validator import MoveValidator
from domain.entities.board import Board
from domain.entities.player import Player


class GameState:
    def __init__(self, board: Board, current_player: Player):
        self._board = board
        self._current_player = current_player

    @property
    def board(self):
        return self._board

    @property
    def current_player(self):
        return self._current_player

    def get_available_moves(self):
        cells = self._board.get_cells()
        return [i for i, cell in enumerate(cells) if cell == ' ']

    def apply_move(self, index: int):
        MoveValidator.validate(self, index)

        new_board = self._board.place_mark(index, self._current_player.symbol)

        next_symbol = 'O' if self._current_player.symbol == 'X' else 'X'
        next_player = Player(symbol=next_symbol)

        return GameState(new_board, next_player)

    def get_winner(self):
        return WinChecker.check(self._board)

    def is_terminal(self):
        return self.get_winner() is not None or self._board.is_full()