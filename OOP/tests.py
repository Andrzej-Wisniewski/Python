import unittest
from card import Card
from deck import Deck


class CardTest(unittest.TestCase):
    def setUp(self):
        self.card = Card("Hearts", "A")

    def test_init(self):
        self.assertEqual(self.card.suit, "Hearts")
        self.assertEqual(self.card.value, "A")

    def test_repr(self):
        self.assertEqual(repr(self.card), "A of Hearts")

    def test_attributes_are_not_mutated_by_repr(self):
        _ = repr(self.card)
        self.assertEqual(self.card.suit, "Hearts")
        self.assertEqual(self.card.value, "A")


class DeckTests(unittest.TestCase):
    def setUp(self):
        self.deck = Deck()

    def test_init(self):
        self.assertTrue(isinstance(self.deck.cards, list))
        self.assertEqual(len(self.deck.cards), 52)
        self.assertTrue(all(isinstance(card, Card) for card in self.deck.cards))

    def test_init_contains_all_unique_cards(self):
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        expected_pairs = {(suit, value) for suit in suits for value in values}
        actual_pairs = {(card.suit, card.value) for card in self.deck.cards}
        self.assertEqual(len(self.deck.cards), 52)
        self.assertEqual(actual_pairs, expected_pairs)

    def test_count(self):
        self.assertEqual(self.deck.count(), 52)
        self.deck.cards.pop()
        self.assertEqual(self.deck.count(), 51)

    def test_deal_cards_partial(self):
        cards = self.deck._deal(5)
        self.assertEqual(len(cards), 5)
        self.assertEqual(self.deck.count(), 47)
        self.assertTrue(all(isinstance(card, Card) for card in cards))
        for card in cards:
            self.assertNotIn(card, self.deck.cards)

    def test_deal_cards_all_remaining_when_more_than_count(self):
        self.deck._deal(40)
        cards = self.deck._deal(20)
        self.assertEqual(len(cards), 12)
        self.assertEqual(self.deck.count(), 0)

    def test_deal_cards(self):
        cards = self.deck._deal(100)
        self.assertEqual(len(cards), 52)
        self.assertEqual(self.deck.count(), 0)

    def test_deal_no_cards(self):
        self.deck._deal(self.deck.count())
        with self.assertRaises(ValueError):
            self.deck._deal(1)

    def test_deal_card(self):
        card = self.deck.deal_card()
        self.assertIsInstance(card, Card)
        self.assertEqual(self.deck.count(), 51)
        self.assertNotIn(card, self.deck.cards)

    def test_deal_card_until_empty_then_raises(self):
        for _ in range(52):
            self.deck.deal_card()
        self.assertEqual(self.deck.count(), 0)
        with self.assertRaises(ValueError):
            self.deck.deal_card()

    def test_deal_hand(self):
        cards = self.deck.deal_hand(20)
        self.assertEqual(len(cards), 20)
        self.assertEqual(self.deck.count(), 32)
        self.assertTrue(all(isinstance(card, Card) for card in cards))

    def test_deal_hand_more_than_remaining(self):
        self.deck._deal(47)
        cards = self.deck.deal_hand(10)
        self.assertEqual(len(cards), 5)
        self.assertEqual(self.deck.count(), 0)

    def test_deal_hand_empty_deck_raises(self):
        self.deck._deal(self.deck.count())
        with self.assertRaises(ValueError):
            self.deck.deal_hand(5)

    def test_shuffle_full_deck(self):
        cards = self.deck.cards[:]
        self.deck.shuffle()
        self.assertNotEqual(cards, self.deck.cards)
        self.assertEqual(self.deck.count(), 52)
        self.assertCountEqual(cards, self.deck.cards)

    def test_shuffle_not_full_deck(self):
        self.deck._deal(1)
        with self.assertRaises(ValueError):
            self.deck.shuffle()


if __name__ == "__main__":
    unittest.main()