"""Tests wordle for reading a players word, loading the word list
, making a word into a list
"""
from wordle import load_words, make_word, word_check


def test_load_words_ordinary():
    """tests a basic reading of a file of words and returning those words"""
    assert load_words("word_list_test.txt") == ['loves', 'money', 'brain']


def test_load_words_edge():
    """tests a case were the Word file does not exist and returning a blank list"""
    assert load_words("blabla.txt") == []


def test_make_words_ordinary():
    """tests a basic case of making a hidden word into a list and returning tha list"""
    assert make_word("apple") == ['a', 'p', 'p', 'l', 'e']


def test_make_words_edge():
    """tests an edge case of where the word is too long and returning that list"""
    assert make_word("apple\n") == ['a', 'p', 'p', 'l', 'e']


def test_word_check_ordinary():
    """tests a case for the correct word and returning the correct results"""
    assert word_check(["g", "r", "a", "p", "e"], ["g", "r", "a", "p", "e"]) == ["G", "G", "G", "G", "G"]


def test_word_check_basic():
    """tests a case for a regular guess and returning the correct results"""
    assert word_check(["a", "b", "c", "d", "e"], ["a", "x", "c", "y", "e"]) == ["G", "R", "G", "R", "G"]


def test_word_check_same_letters():
    """tests a case where a word has more than one of the same letter and returning the correct results"""
    assert word_check(["l", "o", "o", "p", "s"], ["g", "r", "o", "u", "p"]) == ["R", "R", "G", "R", "Y"]
