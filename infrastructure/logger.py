class Logger:

    def log_move(self, player_symbol, move):
        print(f"Player {player_symbol} played at cell {move}")

    def log_result(self, result):
        print(result)