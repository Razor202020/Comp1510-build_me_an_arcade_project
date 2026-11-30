"""tests hang man for loading words, making sure a guess is valid
,and checking if a letter is in the hidden word
"""
from hangman import load_words, guess_valid, letter_check


def test_load_words():
    """tests a basic reading of a file of words and returning the list"""
    assert load_words("word_list_test.txt") == ['loves', 'money', 'brain']


def test_load_words_edge():
    """tests a case were the Word file does not exist and returning the blank list"""
    assert load_words("blabla.txt") == []


def test_guess_valid():
    """test to see if guess_valid will return true if the guessed letter is not in guessed_letters"""
    assert guess_valid("l", ["o", "p"]) == True


def test_guess_valid_same_letter():
    """tests to see if guess_valid will return false
    if a letter is already in guessed_letters"""
    assert guess_valid("x", ["x", "p"]) == False


def test_guess_valid_not_letter():
    """tests to see if guess_valid will return false
    if a number is entered instead of a letter"""
    assert guess_valid("1", ["p", "a", "l"]) == False


def test_guess_valid_too_long():
    """tests to see if guess_valid will return false if a string longer
    then one is used instead of just one letter"""
    assert guess_valid("spin", ["l", "o"]) == False


def test_letter_check():
    """tests to see if letter_check will mark off a correct letter and return the new display"""
    assert letter_check("h", [], ["h", "e", "l", "l", "o"],
                        [5], ["-" for blank in range(5)]) == ["h", "-", "-", "-", "-"]


def test_letter_check_more_than_one():
    """tests to see if letter_check will mark of more then one letter at a time and return the new display"""
    assert letter_check("l", [], ["h", "e", "l", "l", "o"],
                        [5], ["-" for blank in range(5)]) == ["-", "-", "l", "l", "-"]


def test_letter_check_invalid():
    """tests to see if letter_check will return the old display if the guess in not in the word"""
    assert letter_check("p", [], ["h", "e", "l", "l", "o"],
                        [5], ["-" for blank in range(5)]) == ["-", "-", "-", "-", "-"]




