from ai.random_strategy import RandomStrategy
from application.game_controller import GameController

def test_controller_initialization():
    controller = GameController(RandomStrategy(), RandomStrategy())
    assert controller.current_state is not None

def test_controller_play_returns_valid_result():
    controller = GameController(RandomStrategy(), RandomStrategy())
    result = controller.play()
    assert result in ('X', 'O', None)
