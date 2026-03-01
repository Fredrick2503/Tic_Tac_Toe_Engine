import pytest
from domain.entities.board import Board
from domain.entities.player import Player
from domain.entities.game_state import GameState
from domain.services.move_validator import MoveValidator

def test_valid_move():
    board = Board()
    player = Player(symbol='X')
    state = GameState(board, player)
    MoveValidator.validate(state, 0)

def test_invalid_move_on_occupied():
    board = Board(['X',' ',' ',' ',' ',' ',' ',' ',' '])
    player = Player(symbol='O')
    state = GameState(board, player)

    with pytest.raises(ValueError):
        MoveValidator.validate(state, 0)
