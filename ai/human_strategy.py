from ai.strategy_interface import Strategy


NUMPAD_TO_INDEX = {
    7: 0, 8: 1, 9: 2,
    4: 3, 5: 4, 6: 5,
    1: 6, 2: 7, 3: 8
}


class HumanStrategy(Strategy):

    def choose_move(self, game_state) -> int:
        available = game_state.get_available_moves()

        # Convert internal indices to numpad keys for display
        valid_numpad_keys = [
            key for key, index in NUMPAD_TO_INDEX.items()
            if index in available
        ]

        while True:
            try:
                move = int(input(f"Choose move {valid_numpad_keys}: "))

                if move in NUMPAD_TO_INDEX:
                    internal_index = NUMPAD_TO_INDEX[move]

                    if internal_index in available:
                        return internal_index

                print("Invalid move. Try again.")

            except ValueError:
                print("Enter a valid number.")