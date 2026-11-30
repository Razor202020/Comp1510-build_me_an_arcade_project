# My arcade plan (Jordan Lum)

This is my 1510 term project, built on the starter repo, and includes 3 games: Hangman, Wordle-style wordgame, and black jack

## How to run the Arcade and Tests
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

## The Games and their Scoring

|Game | File | Difficulty | Status   |
| -------- | -------- | -------- | --------|
| Hangman    | hangman.py   | medium    |  Required |
| Wordle-style wordgame | wordle.py   | medium    |  Required|
| Black Jack| blackjack.py      | Bonus game        |  Bonus Game       |

## Game 1: (Hangman)
Your goal is to guess the hidden word by asking if it has a certain Letter, but if the word does not have that letter the hangman starts being built and, you only have 5 tries to guess the word in time.

### Scoring: 
Score is earned when you guess the correct word, you're score is calculated by multiplying your remaining turns by 20.

## Game 2: (Wordle-style wordgame)
Your goal is to guess the hidden five-letter word by inputting different five-letter words in six tries. After you input a five-letter word the program will tell you which letters are in the right spot with the letter (G), which letters are in the word but in the wrong spot with the letter (Y) ,and letters that aren't in the word with the letter (R).

### Scoring:
Score is earned after you guess the correct word, if you guess the word on the first try you get 100 points, if you guess the word in 2-3 guesses you get 50 points, if you guess the word in 4-6 words you get 25 points. If you run out of guesses you lose the game and get 0 points.

## Game 3: (Black jack)
Your goal is to have to get higher number of card value then the dealer without going over 21, this game is played with a standard deck of playing cards without jokers. Jacks, queens and kings are worth 10 and ace is either 1 or 11 depending on the situation.

You are then asked how many chips you want to wager, if you win you get double those points if you lose, you lose the points you bet. You are then dealt 2 cards and the dealer is dealt 2 cards as well but one of his cards is face down. You are then asked whether you want to hit which means be dealt another card or stand with the cards you have. You can hit as many times as you want but if you get above 21 then you lose, then you can choose to stand. Then the dealer reveals his face down card and starts dealing cards to himself until he gets 17 or above. If the Dealers cards go above 21 he also loses. Then you and the dealer compare numbers the player with the highest number that isn't above 21 wins, if there is a tie than no chips are awarded and no chips are lost, you can keep trying to get more chips as many times as you want by playing BlackJack. But when you are done you can leave blackjack with all the chips you won. if you've lost all you're chips you are kicked out of the BlackJack table and awarded 0 score. 1 chip is equal to 1 point in the arcade

## The Contract
A game module defines play(player_name), runs exactly one session, and returns the score as a nonnegative int, where higher is better. The menu is responsible for saving the score, so games never touch scoreboard.json themselves and never call exit().

To plug a new game into the arcade:

1: Put the .py module in the top level arcade folder.
2: Add its module name to GAMES in game.py.

## Scoreboard
game.py saves scores to scoreboard.json in the top level folder. The file is a JSON object keyed by each game's module name, mapping to a list of {"player": ..., "score": ...} records:

```json
{
  "wordle": [
    {
      "player": "jordan",
      "score": 50
    },
    {
      "player": "jordan",
      "score": 100
    }
  ]
}
    
```
If scoreboard.json is missing, malformed, or has the wrong shape, the arcade resets safely.
## Bonus Features Attempted

### A third game, following the same contract +2
Black jack was my third game I choose.
### An original game of your own design, approved in your plan 
Black jack was a game I pitched.