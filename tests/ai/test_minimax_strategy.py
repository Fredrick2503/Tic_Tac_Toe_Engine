from ai.minimax import MinimaxStrategy
from domain.entities.board import Board
from domain.entities.player import Player
from domain.entities.game_state import GameState


def test_minimax_chooses_winning_move():
    board = Board([
        'X','X',' ',
        'O','O',' ',
        ' ',' ',' '
    ])
    player = Player(symbol='X')
    state = GameState(board, player)

    strategy = MinimaxStrategy()
    move = strategy.choose_move(state)

    assert move == 2  # Winning move


def test_minimax_blocks_opponent_win():
    board = Board([
        'O','O',' ',
        'X',' ',' ',
        ' ',' ',' '
    ])
    player = Player(symbol='X')
    state = GameState(board, player)

    strategy = MinimaxStrategy()
    move = strategy.choose_move(state)

    assert move == 2  # Block O