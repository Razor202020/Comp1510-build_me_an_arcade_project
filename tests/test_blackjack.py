"""
test black jack for parsing a row, loading the card deck,
the stand function, calculating the hand value
"""


from blackjack import parse_row, load_deck, stand, hand_value


def test_parse_row():
    """test parse row ordinary case and returning that row"""
    assert parse_row({"name": "Ace", "suit": "Diamonds", "value": "11"}) == {"name": "Ace", "suit": "Diamonds",
                                                                             "value": 11}


def test_parse_row_edge():
    """test a parse row edge case and returning the correct error message"""
    assert parse_row({"name": "Ace", "suit": "Diamonds", "value": "brian"}) == "incorrect value"


def test_load_deck():
    """testing how we load the deck and returning that deck"""
    assert load_deck("deck.csv") == [{'name': 'Ace', 'suit': 'Diamonds', 'value': 11},
                                     {'name': 'Ace', 'suit': 'Clubs', 'value': 11},
                                     {'name': 'Ace', 'suit': 'Hearts', 'value': 11},
                                     {'name': 'Ace', 'suit': 'Spades', 'value': 11},
                                     {'name': 'Two', 'suit': 'Diamonds', 'value': 2},
                                     {'name': 'Two', 'suit': 'Clubs', 'value': 2},
                                     {'name': 'Two', 'suit': 'Hearts', 'value': 2},
                                     {'name': 'Two', 'suit': 'Spades', 'value': 2},
                                     {'name': 'Three', 'suit': 'Diamonds', 'value': 3},
                                     {'name': 'Three', 'suit': 'Clubs', 'value': 3},
                                     {'name': 'Three', 'suit': 'Hearts', 'value': 3},
                                     {'name': 'Three', 'suit': 'Spades', 'value': 3},
                                     {'name': 'Four', 'suit': 'Diamonds', 'value': 4},
                                     {'name': 'Four', 'suit': 'Clubs', 'value': 4},
                                     {'name': 'Four', 'suit': 'Hearts', 'value': 4},
                                     {'name': 'Four', 'suit': 'Spades', 'value': 4},
                                     {'name': 'Five', 'suit': 'Diamonds', 'value': 5},
                                     {'name': 'Five', 'suit': 'Clubs', 'value': 5},
                                     {'name': 'Five', 'suit': 'Hearts', 'value': 5},
                                     {'name': 'Five', 'suit': 'Spades', 'value': 5},
                                     {'name': 'Six', 'suit': 'Diamonds', 'value': 6},
                                     {'name': 'Six', 'suit': 'Clubs', 'value': 6},
                                     {'name': 'Six', 'suit': 'Hearts', 'value': 6},
                                     {'name': 'Six', 'suit': 'Spades', 'value': 6},
                                     {'name': 'Seven', 'suit': 'Diamonds', 'value': 7},
                                     {'name': 'Seven', 'suit': 'Clubs', 'value': 7},
                                     {'name': 'Seven', 'suit': 'Hearts', 'value': 7},
                                     {'name': 'Seven', 'suit': 'Spades', 'value': 7},
                                     {'name': 'Eight', 'suit': 'Diamonds', 'value': 8},
                                     {'name': 'Eight', 'suit': 'Clubs', 'value': 8},
                                     {'name': 'Eight', 'suit': 'Hearts', 'value': 8},
                                     {'name': 'Eight', 'suit': 'Spades', 'value': 8},
                                     {'name': 'Nine', 'suit': 'Diamonds', 'value': 9},
                                     {'name': 'Nine', 'suit': 'Clubs', 'value': 9},
                                     {'name': 'Nine', 'suit': 'Hearts', 'value': 9},
                                     {'name': 'Nine', 'suit': 'Spades', 'value': 9},
                                     {'name': 'Ten', 'suit': 'Diamonds', 'value': 10},
                                     {'name': 'Ten', 'suit': 'Clubs', 'value': 10},
                                     {'name': 'Ten', 'suit': 'Hearts', 'value': 10},
                                     {'name': 'Ten', 'suit': 'Spades', 'value': 10},
                                     {'name': 'Jack', 'suit': 'Diamonds', 'value': 10},
                                     {'name': 'Jack', 'suit': 'Clubs', 'value': 10},
                                     {'name': 'Jack', 'suit': 'Hearts', 'value': 10},
                                     {'name': 'Jack', 'suit': 'Spades', 'value': 10},
                                     {'name': 'Queen', 'suit': 'Diamonds', 'value': 10},
                                     {'name': 'Queen', 'suit': 'Clubs', 'value': 10},
                                     {'name': 'Queen', 'suit': 'Hearts', 'value': 10},
                                     {'name': 'Queen', 'suit': 'Spades', 'value': 10},
                                     {'name': 'King', 'suit': 'Diamonds', 'value': 10},
                                     {'name': 'King', 'suit': 'Clubs', 'value': 10},
                                     {'name': 'King', 'suit': 'Hearts', 'value': 10},
                                     {'name': 'King', 'suit': 'Spades', 'value': 10}]


def test_stand_player_wins():
    """testing stand to see if the player can win and returning the correct score"""
    assert stand([{'name': 'King', 'suit': 'Spades', 'value': 10}],
                 [{'name': 'Seven', 'suit': 'Diamonds', 'value': 7}], 18, 100, 20) == 120


def test_stand_player_lose():
    """tests to see if the player can lose and returning the correct score"""
    assert stand([{'name': 'King', 'suit': 'Spades', 'value': 10}],
                 [{'name': 'Seven', 'suit': 'Diamonds', 'value': 7}], 16, 100, 20) == 80


def test_hand_value():
    """test to see if we can calculate a regular hands value and returning the correct value"""
    assert hand_value([{'name': 'King', 'suit': 'Spades', 'value': 10},
                       {'name': 'Queen', 'suit': 'Spades', 'value': 10}]) == 20


def test_hand_value_ace():
    """tests to see if we can calculate aces and returning the correct value"""
    assert hand_value([{'name': 'Ace', 'suit': 'Diamonds', 'value': 11},
                       {'name': 'Ace', 'suit': 'Clubs', 'value': 11}]) == 12
