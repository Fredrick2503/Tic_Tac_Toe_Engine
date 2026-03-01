import pytest
from domain.entities.board import Board

def test_board_initialization():
    board = Board()
    assert board.get_cells() == [' '] * 9

def test_place_mark_returns_new_board():
    board = Board()
    new_board = board.place_mark(0, 'X')
    assert board.get_cells()[0] == ' '
    assert new_board.get_cells()[0] == 'X'

def test_place_mark_invalid_index():
    board = Board()
    with pytest.raises(ValueError):
        board.place_mark(9, 'X')

def test_place_mark_on_occupied_cell():
    board = Board()
    board2 = board.place_mark(0, 'X')
    with pytest.raises(ValueError):
        board2.place_mark(0, 'O')

def test_board_full():
    board = Board(['X','O','X','O','X','O','X','O','X'])
    assert board.is_full()
