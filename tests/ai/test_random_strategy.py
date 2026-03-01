from ai.random_strategy import RandomStrategy
from domain.entities.board import Board
from domain.entities.player import Player
from domain.entities.game_state import GameState

def test_random_strategy_returns_valid_move():
    board = Board()
    player = Player(symbol='X')
    state = GameState(board, player)

    strategy = RandomStrategy()
    move = strategy.choose_move(state)

    assert move in state.get_available_moves()
