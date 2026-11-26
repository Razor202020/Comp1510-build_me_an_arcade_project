
"""wordle"""
import random

MAX_TRIES = 6


def load_words(path) -> list:
    """to do"""
    data = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            data.append(line)
    return data


def make_word(word_list) -> list:
    """to do"""
    word = word_list[random.randint(0, len(word_list))]
    word = [index for index in word]
    if len(word) > 5:
        word.remove(word[-1])
    return word


def guess_word() -> list:
    """to do"""
    while True:
        guess = input("guess a five letter word: ")
        guess = guess.strip().lower()
        if len(guess) != 5:
            print("please enter a five letter word")
        else:
            break
    guess = [letter for letter in guess]
    return guess


def word_check(secret_word, guess) -> list:
    """to do"""
    accuracy = ["R", "R", "R", "R", "R"]
    count = 0
    amount_letters = {}
    # makes a dict of the amount of letters in secret_word
    for letter in secret_word:
        amount_letters[letter] = amount_letters.get(letter, 0) + 1
    print(amount_letters)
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
    """to do"""
    # word_list = load_words("word_list.txt")
    # secret_word = make_word(word_list)
    score = -50
    secret_word = ["l", "o", "o", "p", "s"]
    print("this is the secret word:", secret_word)
    for tries in range(MAX_TRIES):
        print(f"{player_name} you have {tries + 1} Tries out of {MAX_TRIES}")
        guess = guess_word()
        print(word_check(secret_word, guess))
        if guess == secret_word:
            print(f"Guessed word in {tries + 1} tries out of {MAX_TRIES}")
            if tries == 0:
                score = 100
            elif tries == 1 or tries == 2:
                score = 50
            else:
                score = 25
            return score
    return score


# def main():
#     """to do"""
#     play()

# if __name__ == "__main__":
#     main()
