"""Hang man"""
import random
import json


def load_words(path):
    """
    loads the word list from a text file to word_list and returns that list

    :param path: the text file that we are turning into a list
    :return: the list of all the words for hangman
    """
    data = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                data.append(line.strip())
    except FileNotFoundError, json.JSONDecodeError:
        return []
    return data


def guess_valid(guess, guessed_letters):
    """
    Checks to see if the players guess was a valid guess returns true if valid, returns false if not

    :param guess: the letter guess the player made
    :param guessed_letters: the letters the player has guessed
    :returns: true if guess is valid, false if gues is not valid
    """
    if guess in guessed_letters:
        print(f"You've guessed this before {guess}!")
        return False
    elif guess.isdigit() or len(guess) > 1:
        print(f"Hey {guess} is invalid")
        return False
    return True


def letter_check(guess, guessed_letters, word, lives, display):
    """
    Checks to see if guess the player made is in the secret word and returns the new display if the guess is in the word
    and returns the olf display if it's not

    :param guess: the letter guess the player made
    :param guessed_letters: the letters the player has already guessed
    :param word: the secret word the player is trying to guess
    :param lives: the amount of tries the player has
    :param display: the display the player sees with all the letters they have guessed so far
    :return: the new display after checking if it's in the secret word
    """
    guessed_letters.append(guess)
    if guess in word:
        for letter in range(len(word)):
            if guess == word[letter]:
                display[letter] = guess
        return display
    else:
        print(f"{guess} is Wrong")
        lives.append(lives[-1] - 1)
        print(lives[-1], "Chances left")
        return display


def play(player_name):
    """
    Runs one full session of hangman and returns score

    :param player_name: the player's name as a string
    :return: the session's score as an int
    """
    display = []
    lives = [5]
    score = 20
    word_list = load_words("hangman_word_list.txt")
    hidden_word = list(random.choice(word_list))
    for i in range(len(hidden_word)):
        display.append("-")
    guessed_letters = []
    while True:
        print(display)
        guess = str(input(f"\nGuess Letter {player_name}: ").strip().lower())
        if guess_valid(guess, guessed_letters):
            display = letter_check(guess, guessed_letters, hidden_word, lives, display)
        print(f"Guessed letters: {guessed_letters}")
        if lives[-1] == 0:
            print("You lose!")
            print(f"The word was: {"".join(hidden_word)}")
            return score * lives[-1]
        elif display == hidden_word:
            print("You win")
            print(f"you guessed the word {"".join(hidden_word)}")
            return score * lives[-1]


def main():
    """Runs only Hangman"""
    play("jordan")


if __name__ == "__main__":
    main()
