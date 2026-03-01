from ai.random_strategy import RandomStrategy
from application.game_controller import GameController

def test_random_vs_random_game_completes():
    controller = GameController(RandomStrategy(), RandomStrategy())
    winner = controller.play()
    assert winner in ('X', 'O', None)

def test_game_reaches_terminal_state():
    controller = GameController(RandomStrategy(), RandomStrategy())
    controller.play()
    assert controller.current_state.is_terminal()
