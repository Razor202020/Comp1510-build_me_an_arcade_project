# My arcade plan (Jordan Lum)

This is my 1510 term project, built on the starter repo, and includes 3 games: Hangman, Wordle-style wordgame, and black jack

##How to run the Arcade and Tests
The arcade runs on Python 3.14+ using the standard library only, so no extra packages are needed to play. To run the arcade itself, enter the following command:
```commandline
python3 game.py
```
Setting up testing requires installing pytest as a dev tool inside a virtual environment, which can be done with the following commands:
```commandline
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```
After pytest is installed, the tests can be run with the following command:
```commandline
python3 -m pytest
```