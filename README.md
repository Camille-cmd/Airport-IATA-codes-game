# Airport IATA codes game

A terminal-based game where you guess airports from their IATA codes.  
Built with **Python**, using **Rich**.

Data obtained via [airports-py](https://github.com/aashishvanand/airports-py)

**DISCLAMER : Claude Code has been used to help writting some part of the code.**

## Rules

The goal of the game is to guess the name of an airport from its IATA code.

Each round:

1. The game displays the IATA code of a randomly selected airport.

2. The player chooses how they want to answer:

   1. Direct answer

      * The player types the airport name without any help.
      * Correct answer: +4 points

   2. Four proposals

      * The game shows 4 possible airport names.
      * The player selects the correct one by entering its number.
      * Correct answer: +2 points

   3. Two proposals

      * The game shows 2 possible airport names.
      * The player selects the correct one by entering its number.
      * Correct answer: +1 point

3. If the player answers incorrectly, the game ends immediately.

The final score is the total number of points accumulated during the session.


## Installation

Install uv (if not installed)

`pip install uv`

Create a virtual environment

`uv venv`

Sync dependencies

`uv sync`

Run the game

`uv run main.py`
