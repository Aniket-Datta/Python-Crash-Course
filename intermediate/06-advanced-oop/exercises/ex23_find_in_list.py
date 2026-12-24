# "in" uses __eq__ to compare your object with each item in the list
class Card:
    def __init__(self, suit, number):
        self.suit = suit
        self.number = number

    def __eq__(self, other):
        return self.suit == other.suit and self.number == other.number


hand = [Card("hearts", 7), Card("spades", 2)]
print(Card("spades", 2) in hand)   # True  - a new object, but equal
print(Card("clubs", 9) in hand)    # False
