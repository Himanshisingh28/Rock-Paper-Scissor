import random
import argparse
import sys

CHOICES = ("rock", "paper", "scissors")
ALIASES = {
    "r": "rock",
    "p": "paper",
    "s": "scissors",
    "1": "rock",
    "2": "paper",
    "3": "scissors",
}

def parse_args():
    parser = argparse.ArgumentParser(description="Play Rock Paper Scissors")
    parser.add_argument(
        "--best-of",
        type=int,
        default=0,
        help="Play best-of N rounds (odd positive integer). If omitted or 0: play until quit.",
    )
    return parser.parse_args()

def normalize_choice(choice: str):
    if not choice:
        return None
    c = choice.strip().lower()
    return ALIASES.get(c, c) if c in ALIASES or c in ("rock","paper","scissors") else None

def computer_choice():
    return random.choice(CHOICES)

def decide_winner(user: str, comp: str):
    if user == comp:
        return "tie"
    wins = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    return "user" if wins[user] == comp else "computer"

def prompt_user():
    try:
        raw = input("Your move (rock/paper/scissors or r/p/s, q to quit): ")
    except (EOFError, KeyboardInterrupt):
        print()
        return None
    if not raw:
        return None
    if raw.strip().lower() in ("q", "quit", "exit"):
        return None
    return normalize_choice(raw)

def play_round():
    user = prompt_user()
    if user is None:
        return None, None, "quit"
    if user not in CHOICES:
        print("Invalid choice. Try: rock, paper, scissors (or r/p/s).")
        return None, None, "invalid"
    comp = computer_choice()
    result = decide_winner(user, comp)
    return user, comp, result

def print_round(user, comp, result, scores):
    if result == "tie":
        print(f"Both chose {user}. It's a tie.")
    elif result == "user":
        print(f"You chose {user}, computer chose {comp}. You win this round.")
    elif result == "computer":
        print(f"You chose {user}, computer chose {comp}. Computer wins this round.")
    print(f"Score-> You: {scores['user']}  Computer: {scores['computer']}  Ties: {scores['ties']}")

def main():
    args = parse_args()
    best_of = args.best_of
    if best_of is not None and best_of < 0:
        best_of = 0
    if best_of and best_of % 2 == 0:
        print("best-of must be an odd number. Using next odd.")
        best_of += 1

    scores = {"user": 0, "computer": 0, "ties": 0}
    rounds_needed = (best_of // 2) + 1 if best_of else None

    print("Rock Paper Scissors - type r/p/s or rock/paper/scissors. q to quit.")
    try:
        while True:
            user, comp, result = play_round()
            if result == "quit":
                print("Quitting. Final score:")
                print(f"You: {scores['user']}  Computer: {scores['computer']}  Ties: {scores['ties']}")
                break
            if result == "invalid":
                continue
            if result == "tie":
                scores["ties"] += 1
            elif result == "user":
                scores["user"] += 1
            elif result == "computer":
                scores["computer"] += 1

            print_round(user, comp, result, scores)

            if rounds_needed:
                if scores["user"] >= rounds_needed:
                    print("You won the match!")
                    break
                if scores["computer"] >= rounds_needed:
                    print("Computer won the match!")
                    break
    except KeyboardInterrupt:
        print("\nInterrupted. Bye.")
    return 0

if __name__ == "__main__":
    sys.exit(main() or 0)