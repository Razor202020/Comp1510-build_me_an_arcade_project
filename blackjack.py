"""black jack"""
import csv
import random
from operator import indexOf


def parse_row(row):
    """f"""
    return {
        "name": row["name"],
        "suit": row["suit"],
        "value": int(row["value"])
    }


def load_deck(path):
    """f"""
    deck = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                deck.append(parse_row(row))
            except ValueError:
                print("this cards value is bad")
    return deck


def deal_card(deck: list):
    """lol"""
    card = random.choice(deck)
    deck.remove(card)
    return card


def play(player_name):
    """to"""
    deck = load_deck("deck.csv")
    chips = 100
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
    print(deck)
    print(f"Your hand is {players_hand}")
    # ask player to stand or hit

    # find out who won

    # see if they want to keep playing
    return chips


def main():
    """runs only black jack"""
    play("jordan")


if __name__ == "__main__":
    main()
