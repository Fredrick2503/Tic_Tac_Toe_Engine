import random
from ai.strategy_interface import Strategy


class RandomStrategy(Strategy):

    def choose_move(self, game_state) -> int:
        available_moves = game_state.get_available_moves()
        return random.choice(available_moves)