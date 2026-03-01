from ai.strategy_interface import Strategy


class Minimax(Strategy):

    def __init__(self, ai_symbol, tracer=None,depth_limit=0):
        self.ai_symbol = ai_symbol
        self.tracer = tracer
        self.depth_limit = depth_limit

    def choose_move(self, game_state):

        root_id = None
        if self.tracer:
            root_id = self.tracer.create_node(
                parent_id=None,
                depth=0,
                move="ROOT"
            )

        best_score = float('-inf')
        best_move = None

        for move in game_state.get_available_moves():
            score = self._minimax(
                game_state.apply_move(move),
                parent_id=root_id,
                depth=self.depth_limit,
                move=move
            )

            if score > best_score:
                best_score = score
                best_move = move

        if self.tracer:
            self.tracer.set_score(root_id, best_score)

        return best_move

    def _minimax(self, state, parent_id, depth, move):

        node_id = None
        if self.tracer:
            node_id = self.tracer.create_node(
                parent_id,
                depth,
                move
            )

        if state.is_terminal():
            score = self._evaluate(state)
            if self.tracer:
                self.tracer.set_score(node_id, score)
            return score

        if state.current_player.symbol == self.ai_symbol:
            value = float('-inf')
            for m in state.get_available_moves():
                value = max(
                    value,
                    self._minimax(
                        state.apply_move(m),
                        node_id,
                        depth + 1,
                        m
                    )
                )
        else:
            value = float('inf')
            for m in state.get_available_moves():
                value = min(
                    value,
                    self._minimax(
                        state.apply_move(m),
                        node_id,
                        depth + 1,
                        m
                    )
                )

        if self.tracer:
            self.tracer.set_score(node_id, value)

        return value

    def _evaluate(self, state):
        winner = state.get_winner()
        if winner == self.ai_symbol:
            return 1
        elif winner is None:
            return 0
        else:
            return -1