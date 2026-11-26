# My arcade plan

Use this template to draft your plan, then commit your plan and upload it as
one PDF, `arcade-plan.pdf`, by Friday November 13 at 23:59:59 PT. Paste this
markdown into a browser converter such as dillinger.io and export a PDF, or
export from a markdown editor like VS Code. Hand-drawn pages, scanned or
photographed, are just as good. See `example-plan.md` and `example-plan.pdf`
for what a filled-in plan looks like. Commit message: `Add arcade plan`

## Games I chose

(Two required games from the list, with at least one medium or spicy. The
example game does not count. A third game is optional bonus. If you pitch a
game of your own design, list it in the slot it would fill and write "assigned
by instructor" for its difficulty.)

- Game 1: (Hangman) — difficulty medium:
- Game 2: (Wordle-style word
game) — difficulty medium:
- Game 3 (optional bonus): (Black jack) — difficulty assigned
by instructor:

Write each Game section so another student could implement the game without
asking you a question.

## Game 1: (Hangman)

- Rules, in a few sentences: you goal is to guess the hidden word by asking if it has a certain Letter, but if the word does not have that letter the hangman starts being built and, you only have 6 tries to guess the word in time.
- What one turn looks like: you ask the program if it has a certain letter, and it will either say yes and show where that character is in the word or, it will say no and start building the hangman
- How it ends (win, lose, or out of turns): you win if you guess the word before you run out of turns, you lose if you run out of turns and don't guess the hangman
- How a score is earned (the formula or rule, and why higher is better): score is earned when you guess the correct word, if you guess the word on the first try you get 100 points, if you guess the word in 2-3 gueses you get 50 points, if you guess the word in 4-6 words you get 25 points, if you run out of gueses you lose the game and lose 50 points
- Game settings (the fixed numbers or choices that define the game, such as 
  grid size, number of guesses, word length, or question count): the wordbank, how many tries you have

## Game 2: (Wordle-style word
game)

- Rules, in a few sentences: your goal is to guess the hidden five-letter word by inputting different five-letter words in six tries, after you inout a five-letter word the program will tell you which letters are in the right spot with the letter (G), which letters in the word but in the wrong spot with the letter (Y) and letters that aren't in the word with the letter (R)
- What one turn looks like: you input in a five-letter word and then the program tells you which letters are in the right spot, which letters are in the word but in the wrong spot and letters that aren't in the word
- How it ends (win, lose, or out of turns): you win the game if you guess the correct word in six or fewer tries, you lose if you don't guess the word in six tries
- How a score is earned (the formula or rule, and why higher is better): score is earned after you guess the correct word, if you guess the word on the first try you get 100 points, if you guess the word in 2-3 guesses you get 50 points, if you guess the word in 4-6 words you get 25 points, if you run out of guesses you lose the game and lose 50 points
- Game settings (the fixed numbers or choices that define the game, such as
  grid size, number of guesses, word length, or question count): the word bank, the amount of tries, word length

## Game 3: (Black jack)

(Delete this section if you are not doing a bonus game.)

- Rules, in a few sentences: you have to get higher number of card value then the dealer without going over 21, this game is played with a standard deck of playing cards without jokers, jacks, queens and kings are worth 10 and ace is either 1 or 11 depending on the situation. You are dealt 2 cards and the dealer is dealt 2 cards as well but one of his cards is face down, you are then asked whether you want to hit which means be dealt another card or stand with the cards you have,if you choose hit then you pick an amount of points to wager, if you win you get double those points if you lose you lose the points you bet ,you can hit as many times as you want but if you get above 21 then you lose, then you can choose to stand. Then the dealer reveals his face down card and starts dealing cards to himself until he gets 17 or above. Then you and the dealer compare numbers the player with the highest number that isn't above 21 wins.
- What one turn looks like: you get dealt 2 cards and are asked to hit or stand, after your turn the dealer goes and does his turn and then you compare numbers
- How it ends (win, lose, or out of turns): you win if your number is bigger than the dealer, you lose if the dealers number is bigger than yours
- How a score is earned (the formula or rule, and why higher is better): you get a score after you win the round the points you get are the ones you bet times 2, if you lose you lose the amount of points you bet
- Game settings (the fixed numbers or choices that define the game, such as
  grid size, number of guesses, word length, or question count):the deck of cards, 2 cards dealt to each player

## Scoreboard fields

(What you store for every finished game, how a record identifies its game,
and the JSON shape. In the default layout, the module name identifies the
game. If you keep the default layout, say so.)

## My own game (optional)
  I want to do the game black jack, I think it will be a fun challenge to code, it currently is in game 3, it fits the contract cause only one round is played each time
(Pitch a game of your own design if you want to replace a list pick or serve
as your bonus game. Give its name, which slot it fills, and why it fits the
contract. Put its full rules, turn, ending, scoring, and game settings in the
matching Game section. I assign its difficulty if it fills a required slot. A
bonus game may be any difficulty. I approve these through the plan.)
