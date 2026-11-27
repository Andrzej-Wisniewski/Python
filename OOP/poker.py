import random

class Card:
    colors = ("Hearts", "Diamonds", "Clubs", "Spades")
    values = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")
    def __init__ (self, color, value):
        self.color = color
        self.value = value

    def __repr__(self):
        return f"{self.color} of {self.value}"


class Deck:
    def __init__(self):
        self.cards = [Card(color, value) for color in Card.colors for value in Card.values]

    def count(self):
        return len(self.cards)

    def __repr__ (self):
        return f"Deck has {self.count()} cards"

    def _deal(self, num):
        if self.count() == 0:
            raise ValueError("All cards in deck are out")

        elif num <= 0:
            raise ValueError("Number of cards must be positive")

        count_cards = min(num, self.count())

        removed_cards = self.cards[-count_cards:]
        
        del self.cards[-count_cards:]

        return removed_cards

    def shuffle(self):
        if self.count() < 52:
            raise ValueError("Only full decks can be shuffled")
        
        random.shuffle(self.cards)
        return self

    def deal_card(self):
        return self._deal(1)[0]


    def deal_hand(self, hand_size):
        return self._deal(hand_size)

