import wikipediaapi
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt

from game import GameMode

console = Console()

wiki_wiki = wikipediaapi.Wikipedia(user_agent="Airport IATA codes game", language="en")


class GameTUI:
    """Game interface specificities using Rich"""

    def show_welcome(self):
        console.print(Panel("✈ Airport Guessing Game", style="bold cyan"))

    def show_rules(self):
        rules_md = """
        # ✈ Airport Guessing Game – Rules

        The goal is to guess the name of an airport from its IATA code.

        ## How to play

        1. The game displays the IATA code of a randomly selected airport.
        2. You choose how you want to answer:
           - **Direct answer** – type the airport name yourself.
             **Points:** 4
           - **Four proposals** – select the correct airport from 4 options.
             **Points:** 2
           - **Two proposals** – select the correct airport from 2 options.
             **Points:** 1
        3. If your answer is wrong, the game ends immediately.

        ## Scoring

        - Points are accumulated each round based on your chosen mode.
        - Try to maximize your points by answering directly!
        """

        console.print(
            Panel(
                Markdown(rules_md),
                title="[bold cyan]Game Rules[/bold cyan]",
                border_style="bright_blue",
            )
        )

    def show_airport(self, iata: str):
        console.print(f"\n[bold yellow]IATA:[/bold yellow] {iata}")

    def ask_mode(self):
        """Prompt the player to selecto one of the available modes"""
        console.print()
        for i, mode in enumerate(GameMode, 1):
            console.print(f"{i}. {mode.label} ({mode.points} pts)")

        choice = int(
            Prompt.ask("Choice", choices=[str(i) for i in range(1, len(GameMode) + 1)])
        )
        return list(GameMode)[choice - 1]

    def ask_answer(self) -> str:
        """Collect the player's answer"""
        return Prompt.ask("Airport name")

    def show_proposals(self, proposals: list) -> None:
        """Show the player a list of available proposals"""
        for i, p in enumerate(proposals, 1):
            console.print(f"{i}. {p}")

    def ask_proposal(self, proposals_len) -> int:
        """Collect the player's answer, giving him hint on what number he/she could type"""
        return int(
            Prompt.ask(
                "Your answer", choices=[str(i) for i in range(1, proposals_len + 1)]
            )
        )

    def correct(self, points: int) -> None:
        console.print(f"[green]Correct! +{points}[/green]")

    def wrong(self, name: str) -> None:
        console.print(f"[red]Wrong![/red] It was: {name}")

    def show_score(self, score: int) -> None:
        console.print(f"[cyan]Score:[/cyan] {score}")

    def show_wikipedia(self, wikipedia_link: str, airport_name: str) -> None:
        """
        Show a nice wikipedia note
        """
        if wikipedia_link:
            # The wikipedia link can not be used as is with the wikipedia API
            # We need to extract the page title
            wiki_page_title = wikipedia_link.split("/")[-1]
        else:
            # If no wikipedia link available, try to fallback on airport name
            wiki_page_title = airport_name

        wiki_page = wiki_wiki.page(wiki_page_title)
        if not wiki_page.exists():
            console.print(
                Panel("No wikipedia data available", title="", style="bright_magenta")
            )
            return

        panel_text = f"[bold blue]Learn more:[/bold blue] {wiki_page.fullurl}"
        panel_text += f"\n\n{wiki_page.summary.split('\n')[0]}"  # first paragraph
        console.print(
            Panel(panel_text, title=f"{wiki_page.title}", style="bright_magenta")
        )
