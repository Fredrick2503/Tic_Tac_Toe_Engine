from domain.entities.board import Board
from domain.entities.player import Player
from domain.entities.game_state import GameState

def test_apply_move_switches_player():
    board = Board()
    player = Player(symbol='X')
    state = GameState(board, player)

    new_state = state.apply_move(0)

    assert state.current_player.symbol == 'X'
    assert new_state.current_player.symbol == 'O'

def test_apply_move_returns_new_state():
    board = Board()
    player = Player(symbol='X')
    state = GameState(board, player)

    new_state = state.apply_move(0)

    assert state.board.get_cells()[0] == ' '
    assert new_state.board.get_cells()[0] == 'X'

def test_terminal_state_win():
    board = Board(['X','X','X',' ',' ',' ',' ',' ',' '])
    player = Player(symbol='O')
    state = GameState(board, player)

    assert state.is_terminal()
