from ai.strategy_interface import Strategy


class AlphaBeta(Strategy):

    def __init__(self, ai_symbol, tracer=None):
        self.ai_symbol = ai_symbol
        self.tracer = tracer

    def choose_move(self, game_state):

        alpha = float('-inf')
        beta = float('inf')

        best_score = float('-inf')
        best_move = None

        for move in game_state.get_available_moves():
            score = self._alphabeta(
                game_state.apply_move(move),
                depth=1,
                alpha=alpha,
                beta=beta,
                parent_id=None,
                move=move
            )

            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

        return best_move

    def _alphabeta(self, state, depth, alpha, beta, parent_id, move):

        node_id = None
        if self.tracer:
            node_id = self.tracer.create_node(
                parent_id,
                depth,
                move,
                alpha,
                beta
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
                    self._alphabeta(
                        state.apply_move(m),
                        depth + 1,
                        alpha,
                        beta,
                        node_id,
                        m
                    )
                )
                alpha = max(alpha, value)
                if alpha >= beta:
                    if self.tracer:
                        self.tracer.mark_pruned(node_id)
                    break
        else:
            value = float('inf')
            for m in state.get_available_moves():
                value = min(
                    value,
                    self._alphabeta(
                        state.apply_move(m),
                        depth + 1,
                        alpha,
                        beta,
                        node_id,
                        m
                    )
                )
                beta = min(beta, value)
                if alpha >= beta:
                    if self.tracer:
                        self.tracer.mark_pruned(node_id)
                    break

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