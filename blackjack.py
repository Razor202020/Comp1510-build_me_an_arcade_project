"""black jack"""
import csv
import random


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


def stand(dealers_hand, deck):
    """f"""
    while True:
        dealers_hand.append(deal_card(deck))
        value = hand_value(dealers_hand)
        if value < 17:
            continue
        else:
            break
    return value


def hand_value(hand: list[dict]) -> int:
    """f"""
    total = sum(card["value"] for card in hand)
    aces_as_eleven = sum(1 for card in hand if card["value"] == 11)

    while total > 21 and aces_as_eleven > 0:
        total -= 10
        aces_as_eleven -= 1

    return total


def gameplay(players_hand, deck, chips, bet, dealers_hand):
    """f"""
    while True:
        hand_count = hand_value(players_hand)
        print(f"Your current combined hand value : {hand_count}")
        hit_or_stand = input("Would you like to hit or stand H/S: ").upper()
        if hit_or_stand == "H":
            players_hand.append(deal_card(deck))
            hand_count = hand_value(players_hand)
            if hand_count <= 21:
                continue
            else:
                print(f"YOU BUST {hand_count}")
                return chips - bet
        elif hit_or_stand == "S":
            print("stand function")
            dealer_count = stand(dealers_hand, deck)
            if dealer_count > 21:
                print(f"Dealer bust {dealer_count}")
            elif int(hand_count) > dealer_count:
                print("You beat the dealer")
            else:
                print("You lost")
                return chips - bet
            return chips + (bet * 2)


def one_round(chips, player_name):
    """f"""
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
        return chips - bet
    else:
        print(f"Dealer's hand is {dealers_hand[0]["name"]} of {dealers_hand[0]["suit"]} and one hidden card")
    print(f"Your hand is {players_hand[0]["name"]} of {players_hand[0]["suit"]} and "
          f"{players_hand[1]["name"]} of {players_hand[1]["suit"]}")
    print()
    # hit / stand
    chips = gameplay(players_hand, deck, chips, bet, dealers_hand)
    return chips


def play(player_name):
    """to"""
    game = True
    chips = 100
    while game:
        chips = one_round(chips, player_name)
        again = input("Do you want to play again Y/N: ").upper()
        while True:
            if again == "Y":
                break
            if again == "N":
                game = False
                break
            else:
                again = input("Please enter on of the valid options Y/N: ").upper()
    return chips


def main():
    """runs only black jack"""
    play("jordan")


if __name__ == "__main__":
    main()
