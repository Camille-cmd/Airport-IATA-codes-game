from game import Game, GameMode
from repository import AirportRepository
from tui import GameTUI

# Load the data used in the game (only large airport for now)
repo = AirportRepository("airports.json")
airports = repo.load("large_airport")

game = Game(airports)
ui = GameTUI()

ui.show_welcome()
ui.show_rules()

game_over = False

while not game_over:
    airport = game.next_airport()
    ui.show_airport(airport.iata)

    # Select a game mode to determine how many
    # proposals the player will get to help him/her
    game_mode: GameMode = ui.ask_mode()

    # No help, no proposals
    if game_mode == GameMode.DIRECT:
        answer = ui.ask_answer()

    else:
        # Get n number of proposals to help and display them
        proposals = game.proposals(game_mode.proposals)
        ui.show_proposals(proposals)

        selected_proposal = ui.ask_proposal(game_mode.proposals)
        # Get the actual str corresponding to the selected number
        answer = proposals[selected_proposal - 1]

    if game.check_answer(answer):
        game.add_score(game_mode.points)
        ui.correct(game_mode.points)
    else:
        # This is game over, give the correct answer
        # And bye bye
        ui.wrong(airport.name)
        game_over = True

    ui.show_score(game.score)

    ui.show_wikipedia(airport.wikipedia_link, airport.name)
