"""Wordle"""
import random
import json
MAX_TRIES = 6


def load_words(path) -> list:
    """
    Loads the word.txt file to the word_list and returns that list

    :param path: the text file that we are turning into a list(file)
    :precondition: have a valid file to go through
    :postcondition: you get a list with all of the valid five-letter words
    :return: the list of all the valid five-letter words
    """
    data = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                data.append(line.strip())
    except FileNotFoundError, json.JSONDecodeError:
        return []
    return data


def make_word(word) -> list:
    """
    Makes a word into a list of its characters and returns that word

    :param word: the word you want to turn into a list of its characters(as a string)
    :precondition: the word you are giving this function is exactly five letters
    :postconditon: you get your word that has been turned into a list of its characters
    :return: a list of strings
    """
    word = [index for index in word]
    if len(word) > 5:
        word.remove(word[-1])
    return word


def word_check(secret_word, guess) -> list:
    """
    Checks if the letters are in the right positions and returns the results of these checks in an array

    :param secret_word: the secret word that the player doesn't know(as a string)
    :param guess: the players guess to what the word is(as a string)
    :return: a list of the letters that are in the correct spot, which are in the word but in the wrong spot and
    which are not in the word
    """
    accuracy = ["R", "R", "R", "R", "R"]
    count = 0
    amount_letters = {}
    # makes a dict of the amount of letters in secret_word
    for letter in secret_word:
        amount_letters[letter] = amount_letters.get(letter, 0) + 1
    # checks if the letter is in the right spot
    for letter in guess:
        if letter == secret_word[count]:
            accuracy[count] = "G"
            amount_letters[letter] -= 1
        count += 1
    # checks if letter is in the word but not in the right spot
    count = 0
    for letter in guess:
        if amount_letters.get(letter, 0) > 0 and accuracy[count] == "R":
            accuracy[count] = "Y"
            amount_letters[letter] -= 1
        count += 1
    return accuracy


def play(player_name):
    """
    Runs one full sessions of Wordle and returns the score

    :param player_name: the player's name as a string
    :return: the session's score as an int
    """
    word_list = load_words("word_list.txt")
    secret_word = word_list[random.randint(0, len(word_list))]
    score = -50
    for tries in range(MAX_TRIES):
        print(f"{player_name} you have {tries + 1} Tries out of {MAX_TRIES}")
        while True:
            guess = input("guess a five letter word: ")
            if len(guess) != 5 and guess.strip().lower() not in word_list:
                print("please enter a valid five letter word")
            else:
                break
        guess = make_word(guess.strip().lower())
        print(word_check(make_word(secret_word), guess))
        if guess == make_word(secret_word):
            print(f"Guessed the word {secret_word} in {tries + 1} tries out of {MAX_TRIES}")
            if tries == 0:
                score = 100
            elif tries == 1 or tries == 2:
                score = 50
            else:
                score = 25
            return score
    print(f"You did not manage to guess the word ({secret_word})")
    return score


def main():
    """Run just Wordle"""
    play("jordan")


if __name__ == "__main__":
    main()
