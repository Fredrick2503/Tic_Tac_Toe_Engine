from abc import ABC, abstractmethod


class Strategy(ABC):

    @abstractmethod
    def choose_move(self, game_state) -> int:
        pass