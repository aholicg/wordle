import json
import random
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.game_logic import HangmanGame

def load_words(filepath="data/words.json"):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Could not find word list at {filepath}.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {filepath}.")
        sys.exit(1)

def get_difficulty_settings():
    print("\n--- Select Difficulty ---")
    print("1. Easy (8 wrong guesses allowed, no word length limit)")
    print("2. Medium (6 wrong guesses allowed, minimum length 5)")
    print("3. Hard (4 wrong guesses allowed, minimum length 7)")

    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice == '1':
            return 8, 0 # used in play_game 
        elif choice == '2':
            return 6, 5
        elif choice == '3':
            return 4, 7
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def get_topic(topics):
    print("\n--- Select Topic ---")
    topic_keys = list(topics.keys())
    for i, topic in enumerate(topic_keys, 1):
        print(f"{i}. {topic.capitalize()}")

    while True:
        choice = input(f"Enter choice (1-{len(topic_keys)}): ").strip() #dynamically resolve length of topic_keys
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(topic_keys):
                return topic_keys[index]
        print(f"Invalid choice. Please enter a number between 1 and {len(topic_keys)}.")

def get_random_word(words_dict, topic, min_length):
    word_list = words_dict[topic]
    valid_words = [w for w in word_list if len(w) >= min_length]
    if not valid_words:
        return random.choice(word_list)
    return random.choice(valid_words)

def play_game(word_data):
    print("\n" + "="*30)
    print("Welcome to Hangman!")
    print("="*30)

    topic = get_topic(word_data)
    max_guesses, min_length = get_difficulty_settings()

    secret_word = get_random_word(word_data, topic, min_length)
    game = HangmanGame(secret_word, max_wrong_guesses=max_guesses)

    print(f"\nTopic selected: {topic.capitalize()}")
    print("Let the game begin!")

    while not game.check_win() and not game.check_loss():
        print("\n" + "-"*20)
        print(f"Word: {game.get_word_state()}")
        print(f"Wrong guesses remaining: {game.get_remaining_guesses()}")

        guessed_so_far = sorted(list(game.guessed_letters | game.wrong_guessed_letters))
        print(f"Letters guessed: {', '.join(guessed_so_far) if guessed_so_far else 'None'}")

        guess = input("Guess a letter (or type '?' for a hint): ").strip()

        if guess == '?':
            hint_char, msg = game.use_hint()
            if hint_char:
                print(f"\n[Hint used! The letter '{hint_char}' was revealed. You lost 1 guess.]")
            else:
                print(f"\n[Cannot use hint: {msg}]")
            continue

        is_valid, error_msg = game.is_valid_input(guess)
        if not is_valid:
            print(f"\n[Invalid input: {error_msg}]")
            continue

        result = game.guess(guess)
        if result is True:
            print(f"\n[Good guess! '{guess}' is in the word.]")
        elif result is False:
            print(f"\n[Sorry, '{guess}' is not in the word.]")

    print("\n" + "="*30)
    if game.check_win():
        print("🎉 CONGRATULATIONS! You won! 🎉")
        print(f"The word was: {game.secret_word}")
    else:
        print("💀 GAME OVER! You lost! 💀")
        print(f"The secret word was: {game.secret_word}")
    print("="*30)

def main():
    word_data = load_words()
    while True:
        play_game(word_data)
        while True:
            play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if play_again in ['y', 'n']:
                break
            print("Invalid input. Please enter 'y' or 'n'.")

        if play_again == 'n':
            print("Thanks for playing Hangman! Goodbye.")
            break

if __name__ == "__main__":
    main()
