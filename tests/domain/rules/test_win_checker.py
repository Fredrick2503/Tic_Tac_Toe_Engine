from domain.entities.board import Board
from domain.rules.win_checker import WinChecker

def test_win_row():
    board = Board(['X','X','X',' ',' ',' ',' ',' ',' '])
    winner = WinChecker.check(board)
    assert winner == 'X'

def test_no_winner():
    board = Board()
    winner = WinChecker.check(board)
    assert winner is None
