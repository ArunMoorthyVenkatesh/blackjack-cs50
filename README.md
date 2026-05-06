# Blackjack: Command-Line Card Game

#### Video Demo: https://youtu.be/P6zG4179h0o

#### Description:

## Overview

This project is a fully playable Blackjack game that runs entirely in the terminal, written in Python. It simulates a one-player-versus-dealer casino-style Blackjack experience complete with a betting system, a live bankroll tracker, natural blackjack detection, ace value management, and optional color-coded output. The goal of the project was to implement a classic card game from scratch using Python's standard library, while keeping the codebase clean, modular, and thoroughly tested through clearly separated functions.

The game starts the player with a $1,000 bankroll. Each round, the player places a bet, receives two cards, and must decide to hit or stand against a dealer whose second card is initially hidden — exactly as in a real casino. The dealer follows the standard house rule: hit on any total below 17, stand on 17 or higher. The game continues until the player runs out of money, types Q to quit mid-hand, or declines to play another round.

---

## Files

### `project.py`

This is the sole source file and contains all of the game logic. It is organized into a `main()` function that drives the outer game loop, plus nine helper functions.

**`main()`** runs the game loop. It manages the bankroll, prompts for a bet, deals the opening hands, hides the dealer's hole card, handles the player's Hit/Stand/Quit choices, executes the dealer's turn, evaluates the result, applies the payout or deduction, and asks whether to play again. All user-facing flow is concentrated here so the helper functions stay pure and testable.

**`create_deck()`** builds a standard 52-card deck as a list of dictionaries — each card has a `"rank"` key and a `"suit"` key — and shuffles it with `random.shuffle`. A fresh deck is created at the start of every round. This avoids any card-counting advantage and keeps shuffle state trivially simple: no index tracking, no reshuffle threshold.

**`deal_card(deck)`** pops and returns the top card from the deck list. Using `list.pop()` means the deck shrinks naturally as cards are dealt, eliminating the need for a separate current-index variable.

**`calculate_hand(hand)`** returns the best valid point total for a list of card dictionaries. Face cards (J, Q, K) are worth 10; number cards equal their face value; every Ace starts as 11. If the running total exceeds 21, the function subtracts 10 for each Ace until the hand is valid or no Aces remain to reduce. This single-pass algorithm correctly handles every multi-ace scenario (e.g., A-A-9 = 21, not 31 or 11) without any special-casing.

**`is_blackjack(hand)`** returns `True` only when a hand has exactly two cards and a calculated value of 21. This is important because a natural Blackjack (an Ace plus any ten-value card dealt as the opening two cards) pays 3:2 — one-and-a-half times the bet — and pushes against the dealer's natural rather than being treated as a regular win.

**`check_winner(player_value, dealer_value)`** accepts two integers and returns the string `"player"`, `"dealer"`, or `"tie"`. A busted player always loses regardless of the dealer's total; a busted dealer always loses. Otherwise the higher total wins, and equal totals push. Receiving raw integers rather than card lists makes this function straightforward to unit-test: no card dictionaries need to be assembled in test fixtures.

**`format_hand(hand, hide_second=False)`** converts a list of card dictionaries into a human-readable string such as `K♠  7♥`. The optional `hide_second=True` flag replaces the second card with `[?]`, replicating the real Blackjack experience where the dealer's hole card is face-down during the player's turn. When `colorama` is available, red suits (hearts and diamonds) are printed in red to make scanning the hand faster.

**`get_bet(bankroll)`** loops until the player enters a valid whole-number bet between 1 and their current bankroll. Non-numeric input is caught with a `try/except ValueError` block and rejected with a helpful message. This is the only place where user-entered numbers are parsed, so input validation is centralized.

Two private helpers — **`_print_result`** and **`_ask_play_again`** — handle colored outcome messages and the between-round prompt respectively. The leading underscore signals that they are internal utilities rather than part of the module's public interface.

---

### `test_project.py`

Contains 20 pytest tests covering the four most logic-rich functions: `calculate_hand`, `check_winner`, `is_blackjack`, and `create_deck`.

- `calculate_hand` tests cover simple addition, face-card values, an Ace counted as 11, an Ace forced down to 1 to prevent a bust, two Aces in the same hand, a natural 21, and an explicit bust hand.
- `check_winner` tests cover every outcome branch: player wins, dealer wins, tie, dealer bust, player bust, and a 21-vs-21 push.
- `is_blackjack` tests confirm a true Blackjack with a King, a true Blackjack with a Ten, a three-card 21 (not a natural), and a two-card non-21 hand.
- `create_deck` tests verify the deck contains exactly 52 cards, includes all four suits and all thirteen ranks, contains no duplicate rank-suit combinations, and that two freshly created decks are not in identical order, confirming that shuffling occurs.

---

### `requirements.txt`

Lists a single dependency: `colorama`. This library provides cross-platform ANSI color support — on Windows, ANSI escape codes are not interpreted by the default terminal without a compatibility layer, and `colorama` handles that transparently. Install it with:

```
pip install -r requirements.txt
```

---

## Design Decisions

**Dictionary-based cards instead of a `Card` class or named tuple.** A dedicated class would be more appropriate in a larger project. For a self-contained script, plain dictionaries keep the code shorter and the test setup simpler — there is no constructor to call when building hand fixtures in `test_project.py`.

**New deck every round.** Real casino Blackjack uses a multi-deck shoe and reshuffles after roughly 75% of cards are consumed. For a single-player terminal game the difference in feel is negligible, and creating a fresh 52-card deck every round is easier to reason about, test, and debug. There is no shoe state to track between rounds.

**`colorama` as an optional dependency.** The import is wrapped in a `try/except ImportError` block, setting a global `COLOR` flag to `True` or `False`. Every colored print call checks this flag, so the game runs correctly on any Python environment even if the package is missing. The player never sees an unhandled `ModuleNotFoundError`.

**`check_winner` takes integers, not hand lists.** Passing final point totals instead of raw hands keeps the winner-determination logic completely decoupled from card representation. This separation means the function can be tested with six one-liners instead of assembling card-dictionary lists in every test case.

**3:2 natural Blackjack payout.** The payout is calculated as `int(bet * 1.5)`, truncating any half-dollar result. This matches the standard casino payout rule and rewards the player's best possible opening hand with a meaningful bonus over a plain even-money win.

---

## How to Run

```bash
pip install -r requirements.txt
python project.py
```

Run the full test suite with:

```bash
pytest test_project.py -v
```
