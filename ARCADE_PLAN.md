# My arcade plan (Jordan Lum)

Use this template to draft your plan, then commit your plan and upload it as one PDF, arcade-plan.pdf, by Friday November 13 at 23:59:59 PT. Paste this markdown into a browser converter such as dillinger.io and export a PDF, or export from a markdown editor like VS Code. Hand-drawn pages, scanned or photographed, are just as good. See example-plan.md and example-plan.pdf for what a filled-in plan looks like. Commit message: Add arcade plan

## Game 1: (Hangman)

- Rules, in a few sentences: your goal is to guess the hidden word by asking if it has a certain Letter, but if the word does not have that letter the hangman starts being built and, you only have 5 tries to guess the word in time.
- What one turn looks like: you ask the program if it has a certain letter, and it will either say yes and show where that character is in the word or, it will say no and start building the hangman
- How it ends (win, lose, or out of turns): you win if you guess the word before you run out of turns, you lose if you run out of turns and don't guess the hangman
- How a score is earned (the formula or rule, and why higher is better): score is earned when you guess the correct word, you're score is calculated by multiplying your remaining turns by 20 
- Game settings (the fixed numbers or choices that define the game, such as 
  grid size, number of guesses, word length, or question count): the wordbank, how many tries you have

## Game 2: (Wordle-style wordgame)

- Rules, in a few sentences: your goal is to guess the hidden five-letter word by inputting different five-letter words in six tries, after you input a five-letter word the program will tell you which letters are in the right spot with the letter (G), which letters are in the word but in the wrong spot with the letter (Y) and letters that aren't in the word with the letter (R)
- What one turn looks like: you input in a five-letter word and then the program tells you which letters are in the right spot, which letters are in the word but in the wrong spot and letters that aren't in the word
- How it ends (win, lose, or out of turns): you win the game if you guess the correct word in six or fewer tries, you lose if you don't guess the word in six tries
- How a score is earned (the formula or rule, and why higher is better): score is earned after you guess the correct word, if you guess the word on the first try you get 100 points, if you guess the word in 2-3 guesses you get 50 points, if you guess the word in 4-6 words you get 25 points, if you run out of guesses you lose the game and get 0 points
- Game settings (the fixed numbers or choices that define the game, such as
  grid size, number of guesses, word length, or question count): the word bank, the amount of tries, word length which is 5

## Game 3: (Black jack)

- Rules, in a few sentences: you have to get higher number of card value then the dealer without going over 21, this game is played with a standard deck of playing cards without jokers, jacks, queens and kings are worth 10 and ace is either 1 or 11 depending on the situation. You are dealt 2 cards and the dealer is dealt 2 cards as well but one of his cards is face down, you are then asked whether you want to hit which means be dealt another card or stand with the cards you have,if you choose hit then you pick an amount of points to wager, if you win you get double those points if you lose, you lose the points you bet ,you can hit as many times as you want but if you get above 21 then you lose, then you can choose to stand. Then the dealer reveals his face down card and starts dealing cards to himself until he gets 17 or above. Then you and the dealer compare numbers the player with the highest number that isn't above 21 wins.
- What one turn looks like: you get dealt 2 cards and are asked to hit or stand, after your turn the dealer goes and does his turn and then you compare numbers
- How it ends (win, lose, or out of turns): you win if your number is bigger than the dealer, you lose if the dealers number is bigger than yours
- How a score is earned (the formula or rule, and why higher is better): you get a score after you win the round the points you get are the ones you bet times 2, if you lose you lose the amount of points you bet
- Game settings (the fixed numbers or choices that define the game, such as
  grid size, number of guesses, word length, or question count):the deck of cards, you're staring chips

## Scoreboard fields

Every finished game records the player’s name and the score. This plan keeps
the default layout, with the game’s module name as the key, so each game’s
records sit under its own name and the scoreboard screen shows each game’s
best score and who set it:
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

