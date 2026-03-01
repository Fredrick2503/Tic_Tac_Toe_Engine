from domain.entities.board import Board
from domain.entities.player import Player
from domain.entities.game_state import GameState


class GameController:
    def __init__(self, strategy_x, strategy_o, logger=None):
        """
        strategy_x: Strategy object for Player X
        strategy_o: Strategy object for Player O
        logger: optional logger (infrastructure layer)
        """
        self._strategy_x = strategy_x
        self._strategy_o = strategy_o
        self._logger = logger

        self._initialize_game()

    def _initialize_game(self):
        board = Board()
        player_x = Player(symbol='X')
        self._current_state = GameState(board, player_x)

    @property
    def current_state(self):
        return self._current_state

    def play(self):
        """
        Runs the game loop until terminal state.
        Returns winner symbol ('X' or 'O') or None for draw.
        """

        while not self._current_state.is_terminal():

            current_player = self._current_state.current_player

            # Select strategy based on player
            if current_player.symbol == 'X':
                strategy = self._strategy_x
            else:
                strategy = self._strategy_o

            # Strategy chooses move
            move = strategy.choose_move(self._current_state)

            # Apply move (GameState handles validation + switching)
            self._current_state = self._current_state.apply_move(move)

            if self._logger:
                self._logger.log_move(current_player.symbol, move)

        winner = self._current_state.get_winner()

        if self._logger:
            if winner:
                self._logger.log_result(f"Winner: {winner}")
            else:
                self._logger.log_result("Draw")

        return winner