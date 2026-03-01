import pytest
from domain.entities.player import Player

def test_player_creation():
    player = Player("Alice", "X")
    assert player.symbol == "X"
    assert player.name == "Alice"

def test_invalid_symbol():
    with pytest.raises(ValueError):
        Player(symbol="Z")
