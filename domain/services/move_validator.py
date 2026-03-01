class MoveValidator:

    @staticmethod
    def validate(game_state, index: int):
        if game_state.is_terminal():
            raise ValueError("Game already finished.")

        if index not in game_state.get_available_moves():
            raise ValueError("Invalid move.")