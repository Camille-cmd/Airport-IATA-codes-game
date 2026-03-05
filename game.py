import random
from enum import Enum

from repository import Airport


class GameMode(Enum):
    """
    The player can choose the have a selection of proposals to
    help him/her find the answer
    """

    DIRECT = ("Direct answer", 4, 0)
    SQUARE = ("Four proposals", 2, 4)
    DUO = ("Two proposals", 1, 2)

    def __init__(self, label: str, points: int, proposals: int):
        self.label = label
        self.points = points
        self.proposals = proposals


class Game:
    """Game logic"""

    def __init__(self, airports: list[Airport]):
        self.airports = airports
        self.score = 0

        self.current: Airport

    def next_airport(self) -> Airport:
        # self.current = random.choice(self.airports)
        self.current = [a for a in self.airports if a.iata == "GBE"][0]
        return self.current

    def check_answer(self, answer: str) -> bool:
        return answer.lower() == self.current.name.lower()

    def proposals(self, n: int) -> list[str]:
        """Select n proposal to show to the player, along side with the current correct answer"""
        wrong = [a.name for a in self.airports if a.name != self.current.name]
        choices = random.sample(wrong, n - 1)
        choices.append(self.current.name)
        random.shuffle(choices)
        return choices

    def add_score(self, points: int):
        self.score += points
