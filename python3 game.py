import random# Copyright © 2026 Satya Yadav. All rights reserved.
import time
import sys
def print_slow(text, delay=0.03):
    """Prints text slowly for a typewriter effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()
def display_banner():
    print("=" * 50)
    print("      🎮  NUMBER GUESSING ADVENTURE GAME  🎮      ")
    print("=" * 50)
    print()
def start_game():
    display_banner()
    print_slow("Welcome, Adventurer made by Satya Yadav! 🌟")
    print_slow("I have selected a secret number between 1 and 50.")
    print_slow("Can you guess it? I will give you hints along the way.")
    print()
    secret_number = random.randint(1, 50)
    attempts = 0
    max_attempts = 3
    print_slow(f"You have a maximum of {max_attempts} attempts. Good luck! 🍀")
    print("-" * 50)
    while attempts < max_attempts:
        try:
            user_input = input(f"\n[Attempt {attempts + 1}/{max_attempts}] Enter your guess (1-50): ")
            guess = int(user_input)
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
            continue
        if guess < 1 or guess > 50:
            print("❌ Out of bounds! Please guess a number between 1 and 50.")
            continue
        attempts += 1
        if guess < secret_number:
            print_slow("📉 Too low! Try a higher number. ⬆️")
        elif guess > secret_number:
            print_slow("📈 Too high! Try a lower number. ⬇️")
        else:
            print()
            print("🎉" * 15)
            print_slow(f"🏆 CONGRATULATIONS! Kyu re madharchood kar liya kya Guess  ({secret_number}) in {attempts} attempts! 🎉")
            print("🎉" * 15)
            break
    else:
        print()
        print_slow(f"💀 Game Over! FUCK OFF sab attempts katham kya Lund aadmi ho yrr ek number guess nhi kar paa rhe.Ye raha wo number2 {secret_number}. 😢")
    print()
    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again == 'yes' or play_again == 'y':
        print("\n" * 3)
        start_game()
    else:
        print_slow("\nThank you for playing! Goodbye! 👋")
if __name__ == "__main__":
    start_game()
