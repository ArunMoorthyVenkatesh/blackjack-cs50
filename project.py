import random
import sys

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR = True
except ImportError:
    COLOR = False

SUITS = ["♠", "♥", "♦", "♣"]
RED_SUITS = {"♥", "♦"}
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


def main():
    print("\n" + "=" * 42)
    print("            BLACKJACK")
    print("=" * 42)
    bankroll = 1000
    print(f"Starting bankroll: ${bankroll}")

    while bankroll > 0:
        print(f"\n{'─' * 42}")
        print(f"Bankroll: ${bankroll}")

        bet = get_bet(bankroll)
        deck = create_deck()

        player_hand = [deal_card(deck), deal_card(deck)]
        dealer_hand = [deal_card(deck), deal_card(deck)]

        print(f"\nDealer: {format_hand(dealer_hand, hide_second=True)}")
        print(f"You:    {format_hand(player_hand)}  [{calculate_hand(player_hand)}]")

        # Natural blackjack check
        if is_blackjack(player_hand):
            print(f"\nDealer: {format_hand(dealer_hand)}  [{calculate_hand(dealer_hand)}]")
            if is_blackjack(dealer_hand):
                _print_result("PUSH — Both Blackjack!", "tie")
            else:
                payout = int(bet * 1.5)
                bankroll += payout
                _print_result(f"BLACKJACK! You win ${payout}!", "win")
            if not _ask_play_again(bankroll):
                break
            continue

        # Player's turn
        busted = False
        while True:
            try:
                action = input("\n(H)it, (S)tand, or (Q)uit: ").strip().upper()
            except (KeyboardInterrupt, EOFError):
                print(f"\nFinal bankroll: ${bankroll}")
                sys.exit(0)

            if action == "Q":
                print(f"\nFinal bankroll: ${bankroll}")
                sys.exit(0)
            elif action == "H":
                player_hand.append(deal_card(deck))
                val = calculate_hand(player_hand)
                print(f"You:    {format_hand(player_hand)}  [{val}]")
                if val > 21:
                    bankroll -= bet
                    _print_result(f"BUST! You lose ${bet}.  Bankroll: ${bankroll}", "loss")
                    busted = True
                    break
            elif action == "S":
                break

        if busted:
            if not _ask_play_again(bankroll):
                break
            continue

        # Dealer's turn
        print(f"\nDealer: {format_hand(dealer_hand)}  [{calculate_hand(dealer_hand)}]")
        while calculate_hand(dealer_hand) < 17:
            dealer_hand.append(deal_card(deck))
            val = calculate_hand(dealer_hand)
            print(f"Dealer hits → {format_hand(dealer_hand)}  [{val}]")

        result = check_winner(calculate_hand(player_hand), calculate_hand(dealer_hand))
        if result == "player":
            bankroll += bet
            _print_result(f"YOU WIN ${bet}!  Bankroll: ${bankroll}", "win")
        elif result == "dealer":
            bankroll -= bet
            _print_result(f"DEALER WINS. You lose ${bet}.  Bankroll: ${bankroll}", "loss")
        else:
            _print_result(f"PUSH — It's a tie!  Bankroll: ${bankroll}", "tie")

        if not _ask_play_again(bankroll):
            break

    if bankroll <= 0:
        print("\nOut of money! Game over.")
    print(f"Final bankroll: ${bankroll}\nThanks for playing!")


def create_deck():
    """Return a freshly shuffled standard 52-card deck."""
    deck = [{"rank": rank, "suit": suit} for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck


def deal_card(deck):
    """Pop and return the top card from the deck."""
    return deck.pop()


def calculate_hand(hand):
    """Return the best valid point total for a hand, treating aces as 11 or 1."""
    value = 0
    aces = 0
    for card in hand:
        rank = card["rank"]
        if rank in ("J", "Q", "K"):
            value += 10
        elif rank == "A":
            aces += 1
            value += 11
        else:
            value += int(rank)
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value


def is_blackjack(hand):
    """Return True only for a two-card natural 21."""
    return len(hand) == 2 and calculate_hand(hand) == 21


def check_winner(player_value, dealer_value):
    """Return 'player', 'dealer', or 'tie' based on final hand values."""
    if player_value > 21:
        return "dealer"
    if dealer_value > 21 or player_value > dealer_value:
        return "player"
    if player_value < dealer_value:
        return "dealer"
    return "tie"


def format_hand(hand, hide_second=False):
    """Return a printable string of cards, optionally concealing the second card."""
    parts = []
    for i, card in enumerate(hand):
        if hide_second and i == 1:
            parts.append("[?]")
        else:
            label = f"{card['rank']}{card['suit']}"
            if COLOR and card["suit"] in RED_SUITS:
                label = Fore.RED + label + Style.RESET_ALL
            parts.append(label)
    return "  ".join(parts)


def get_bet(bankroll):
    """Prompt and return a valid integer bet within the player's bankroll."""
    while True:
        try:
            bet = int(input(f"Bet (1–{bankroll}): $"))
            if 1 <= bet <= bankroll:
                return bet
            print(f"Enter a value between 1 and {bankroll}.")
        except ValueError:
            print("Please enter a whole number.")


def _print_result(message, outcome):
    if COLOR:
        color = {"win": Fore.GREEN, "loss": Fore.RED, "tie": Fore.YELLOW}.get(outcome, "")
        print(f"\n{color}{message}{Style.RESET_ALL}")
    else:
        print(f"\n{message}")


def _ask_play_again(bankroll):
    if bankroll <= 0:
        return False
    try:
        return input("\nPlay again? (Y/N): ").strip().upper() == "Y"
    except (KeyboardInterrupt, EOFError):
        return False


if __name__ == "__main__":
    main()
