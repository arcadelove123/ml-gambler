import random

class Card:
    def __init__(self, suit, rank, value):
        self.suit = suit
        self.rank = rank
        self.value = value

    def __str__(self):
        return (f"{self.rank} of {self.suit}")

    def __repr__(self):
        return (f"Card (suit: {self.suit}, rank: {self.rank}, value: {self.value})")

class Deck:
    def __init__(self):
        self.cards = self.build_deck()
        self.refill_limit = 17

    def draw_card(self):
        card = self.cards.pop(0)

        return card
            

    def refill_deck(self):
        if len(self.cards) <= self.refill_limit:
            self.cards = self.build_deck()

    def build_deck(self):
        new_deck = []
        card_values = [
            ("Ace", 11), ("Two", 2), ("Three", 3), ("Four", 4), 
            ("Five", 5), ("Six", 6), ("Seven", 7), ("Eight", 8), 
            ("Nine", 9), ("Ten", 10), ("Jack", 10), ("Queen", 10), ("King", 10)
        ]
        for suit in ["hearts", "diamonds", "spades", "clubs"]:
            for rank, value in card_values:
                new_deck.append(Card(suit, rank, value))

        random.shuffle(new_deck)

        return new_deck


