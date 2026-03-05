import json
from dataclasses import dataclass


@dataclass
class Airport:
    iata: str
    name: str
    type: str
    wikipedia_link: str


class AirportRepository:
    """Load airport data from the selected file"""

    def __init__(self, path: str):
        self.path = path

    def load(self, airport_type: str | None = None) -> list[Airport]:
        with open(self.path) as f:
            data = json.load(f)

        # Extract the data needed
        airports = [
            Airport(
                iata=a["iata"],
                name=a["airport"],
                type=a["type"],
                wikipedia_link=a["wikipedia"],
            )
            for a in data
        ]

        if airport_type:
            airports = [a for a in airports if a.type == airport_type]

        return airports
