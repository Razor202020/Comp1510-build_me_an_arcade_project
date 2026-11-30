"""black jack"""
import csv
import random


def parse_row(row):
    """
    takes the numbered values in a line and turn them into integers and then returns it

    :param row: a row from the deck.csv
    :return: the fixed row with proper values as a dict with lists
    """
    try:
        return {
            "name": row["name"],
            "suit": row["suit"],
            "value": int(row["value"])
        }
    except ValueError:
        return "incorrect value"


def load_deck(path) -> list[dict]:
    """
    Loads deck.csv as a list of records which are the cards and returns the deck

    :param path: the file I want to go through
    :return: a list of records which are the cards
    """
    deck = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                deck.append(parse_row(row))
            except ValueError:
                print("this cards value is bad")
    return deck


def deal_card(deck: list) -> dict:
    """
    Returns a card from the deck

    :param deck: the deck of cars we are drawing from
    :return: a card from the deck
    """
    card = random.choice(deck)
    deck.remove(card)
    return card


def stand(dealers_hand, deck, hand_count, chips, bet) -> int:
    """
    The dealers turn and checks to see who won the round and returns chips

    :param dealers_hand: The dealers hand of cards
    :param deck: the deck of cards we are using to draw from
    :param hand_count: the players combined hand value
    :param chips: the amount of chips the player has
    :param bet: the amount of chips the player bet
    :return: the amount of chips the player will have after this round
    """
    while True:
        dealers_hand.append(deal_card(deck))
        dealer_count = hand_value(dealers_hand)
        if dealer_count < 17:
            continue
        else:
            break
    if dealer_count > 21:
        print(f"Dealer bust {dealer_count}")
        print(f"You win {bet} Chips ")
    elif hand_count > dealer_count:
        print("You beat the dealer")
        print(f"Your combined hand value: {hand_count} > dealers combined hand value: {dealer_count}")
        print(f"You win {bet} Chips ")
    elif hand_count == dealer_count:
        print(f"There was a tie: {hand_count}")
        print("no chips are awarded and no chips are lost")
        return chips
    else:
        print(f"dealers combined hand value: {dealer_count} > Your combined hand value: {hand_count}")
        print(f"You lost {bet} Chips")
        return chips - bet
    return chips + bet


def hand_value(hand: list[dict]) -> int:
    """
    calculates the cards in hand combined value and returns that hand value

    :param hand: the hand of cards we are calculating
    :return: an integer of the combined value of the hand of cards
    """
    total = sum([card["value"] for card in hand])
    aces_as_eleven = sum(1 for card in hand if card["value"] == 11)
    while total > 21 and aces_as_eleven > 0:
        total -= 10
        aces_as_eleven -= 1
    return total


def hit_or_stand(players_hand, deck, chips, bet, dealers_hand):
    """
    Asks the player whether to hit or stand and returns chips

    :param players_hand: the players hand of cards
    :param deck: the deck of cards we're using to play the game
    :param chips: the players amount of chips
    :param bet: the amount of chips the player bet
    :param dealers_hand: the dealers hand of cards
    :return: the amount of chips the player will have after one round
    """
    while True:
        hand_count = hand_value(players_hand)
        print(f"Your current combined hand value : {hand_count}")
        user_choice = input("Would you like to hit or stand H/S: ").upper()
        if user_choice == "H":
            players_hand.append(deal_card(deck))
            hand_count = hand_value(players_hand)
            if hand_count <= 21:
                continue
            else:
                print(f"You Bust {hand_count}")
                return chips - bet
        elif user_choice == "S":
            chips = stand(dealers_hand, deck, hand_count, chips, bet)
            return chips


def one_round(chips, player_name):
    """
    Does One round of black jack and returns the chips

    :param chips: the amount of chips the player has
    :param player_name: the players name
    :return: the players score after plating blackjack
    """
    deck = load_deck("deck.csv")
    print(f"Chips: {chips}")
    # choose how many chips to bet
    bet = int(input(f"How many chips do you want to bet {player_name}: "))
    while True:
        if bet > chips:
            bet = int(input(f"please enter a valid amount of chips you only have {chips}: "))
        else:
            break
    # deal cards
    players_hand = [deal_card(deck), deal_card(deck)]
    dealers_hand = [deal_card(deck), deal_card(deck)]
    # check to see if dealer wins automatically
    if dealers_hand[0]["value"] + dealers_hand[0]["value"] == 21:
        print("dealer won they go black jack in there opening hand")
        print(f"you lose {bet} chips")
        return chips - bet
    else:
        print()
        print(f"Dealer's hand is {dealers_hand[0]["name"]} of {dealers_hand[0]["suit"]} and one hidden card")
    print(f"Your hand is {players_hand[0]["name"]} of {players_hand[0]["suit"]} and "
          f"{players_hand[1]["name"]} of {players_hand[1]["suit"]}")
    print()
    # hit / stand
    chips = hit_or_stand(players_hand, deck, chips, bet, dealers_hand)
    return chips


def play(player_name):
    """
    Runs one full session of Black jack and returns Chips which are score

    :param player_name: the player's name as a string
    :return: the session's score/chips as an int
    """
    game = True
    chips = 100
    while game:
        chips = one_round(chips, player_name)
        again = input("Do you want to play again Y/N: ").upper()
        while True:
            if again == "Y":
                break
            elif again == "N":
                game = False
                break
            else:
                again = input("Please enter on of the valid options Y/N: ").upper()
    if chips is None or chips < 0:
        return 0
    return chips


def main():
    """runs only black jack"""
    play("jordan")


if __name__ == "__main__":
    main()
