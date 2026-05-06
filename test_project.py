import pytest
from project import calculate_hand, check_winner, is_blackjack, create_deck


# ── calculate_hand ────────────────────────────────────────────────────────────

def test_calculate_hand_simple():
    hand = [{"rank": "5", "suit": "♠"}, {"rank": "7", "suit": "♥"}]
    assert calculate_hand(hand) == 12


def test_calculate_hand_face_cards():
    hand = [{"rank": "K", "suit": "♠"}, {"rank": "Q", "suit": "♥"}]
    assert calculate_hand(hand) == 20


def test_calculate_hand_ace_as_eleven():
    hand = [{"rank": "A", "suit": "♠"}, {"rank": "9", "suit": "♥"}]
    assert calculate_hand(hand) == 20


def test_calculate_hand_ace_drops_to_one():
    # A + 5 + 9 = 25 → ace drops → 15
    hand = [
        {"rank": "A", "suit": "♠"},
        {"rank": "5", "suit": "♥"},
        {"rank": "9", "suit": "♦"},
    ]
    assert calculate_hand(hand) == 15


def test_calculate_hand_double_ace():
    # A + A + 9 = 31 → one ace drops → 21
    hand = [
        {"rank": "A", "suit": "♠"},
        {"rank": "A", "suit": "♥"},
        {"rank": "9", "suit": "♦"},
    ]
    assert calculate_hand(hand) == 21


def test_calculate_hand_blackjack():
    hand = [{"rank": "A", "suit": "♠"}, {"rank": "K", "suit": "♥"}]
    assert calculate_hand(hand) == 21


def test_calculate_hand_bust():
    hand = [
        {"rank": "10", "suit": "♠"},
        {"rank": "8", "suit": "♥"},
        {"rank": "6", "suit": "♦"},
    ]
    assert calculate_hand(hand) == 24


# ── check_winner ──────────────────────────────────────────────────────────────

def test_check_winner_player_wins():
    assert check_winner(20, 18) == "player"


def test_check_winner_dealer_wins():
    assert check_winner(15, 20) == "dealer"


def test_check_winner_tie():
    assert check_winner(18, 18) == "tie"


def test_check_winner_dealer_busts():
    assert check_winner(19, 22) == "player"


def test_check_winner_player_busts():
    assert check_winner(22, 18) == "dealer"


def test_check_winner_both_21():
    assert check_winner(21, 21) == "tie"


# ── is_blackjack ──────────────────────────────────────────────────────────────

def test_is_blackjack_true():
    hand = [{"rank": "A", "suit": "♠"}, {"rank": "K", "suit": "♥"}]
    assert is_blackjack(hand) is True


def test_is_blackjack_ace_and_ten():
    hand = [{"rank": "A", "suit": "♦"}, {"rank": "10", "suit": "♣"}]
    assert is_blackjack(hand) is True


def test_is_blackjack_three_card_21():
    hand = [
        {"rank": "7", "suit": "♠"},
        {"rank": "7", "suit": "♥"},
        {"rank": "7", "suit": "♦"},
    ]
    assert is_blackjack(hand) is False


def test_is_blackjack_two_cards_not_21():
    hand = [{"rank": "5", "suit": "♠"}, {"rank": "9", "suit": "♥"}]
    assert is_blackjack(hand) is False


# ── create_deck ───────────────────────────────────────────────────────────────

def test_create_deck_size():
    assert len(create_deck()) == 52


def test_create_deck_all_suits():
    deck = create_deck()
    suits = {card["suit"] for card in deck}
    assert suits == {"♠", "♥", "♦", "♣"}


def test_create_deck_all_ranks():
    deck = create_deck()
    ranks = {card["rank"] for card in deck}
    assert ranks == {"2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"}


def test_create_deck_no_duplicates():
    deck = create_deck()
    combos = [(c["rank"], c["suit"]) for c in deck]
    assert len(combos) == len(set(combos))


def test_create_deck_is_shuffled():
    # Two independently created decks should almost never be identical
    deck1 = create_deck()
    deck2 = create_deck()
    pairs = [(c1["rank"] + c1["suit"], c2["rank"] + c2["suit"]) for c1, c2 in zip(deck1, deck2)]
    assert not all(a == b for a, b in pairs)
