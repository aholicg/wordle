import random

class HangmanGame:
    def __init__(self, secret_word, max_wrong_guesses=6):
        """
        Initializes the game with a secret word and maximum allowed wrong guesses.
        """
        self.secret_word = secret_word.lower()
        self.max_wrong_guesses = max_wrong_guesses
        self.wrong_guesses_count = 0
        self.guessed_letters = set()
        self.wrong_guessed_letters = set()
        self.hint_used = False

    def get_word_state(self):
        """
        Returns the current state of the word with correctly guessed letters revealed
        and unguesed letters as underscores.
        """
        state = ""
        for char in self.secret_word:
            if char in self.guessed_letters:
                state += char + " "
            else:
                state += "_ "
        return state.strip()

    def get_remaining_guesses(self):
        return self.max_wrong_guesses - self.wrong_guesses_count

    def is_valid_input(self, guess):
        """
        Validates the input string.
        Returns (is_valid, error_message).
        """
        if not guess:
            return False, "Input cannot be empty."
        if len(guess) != 1:
            return False, "Please guess exactly one letter."
        if not guess.isalpha():
            return False, "Please guess a letter from the alphabet."

        guess_lower = guess.lower()
        if guess_lower in self.guessed_letters or guess_lower in self.wrong_guessed_letters:
            return False, "You already guessed that letter."

        return True, ""

    def guess(self, letter):
        """
        Processes a single letter guess.
        Returns True if the guess is correct, False if incorrect, None if invalid.
        """
        is_valid, _ = self.is_valid_input(letter) # nhận vào 1 input. Ở đây, vì self_is_valid_input() 
        # là hàm trước đó, trả về 1 bool, 1 string mặc định rỗng trong trường hợp không có lỗi gì.
        if not is_valid:
            return None

        letter = letter.lower()

        if letter in self.secret_word:
            self.guessed_letters.add(letter)
            return True
        else:
            self.wrong_guessed_letters.add(letter)
            self.wrong_guesses_count += 1
            return False

    def use_hint(self):
        """
        Reveals one random unrevealed letter from the secret word, at the cost of 1 wrong guess penalty.
        Returns the revealed letter, or None if hint cannot be used.
        """
        if self.hint_used:
            return None, "Hint already used this game."

        if self.get_remaining_guesses() <= 1:
             return None, "Not enough remaining guesses to use a hint."
        
        # this uses list (keep insertion order, allows duplicate). not using set() here bc keep words with 
        # duplicate letters intact.
        unrevealed_letters = [char for char in self.secret_word if char not in self.guessed_letters]

        if not unrevealed_letters: # empty list is False.
            return None, "No letters left to reveal."

        hint_letter = random.choice(unrevealed_letters)
        self.guessed_letters.add(hint_letter)
        self.wrong_guesses_count += 1
        self.hint_used = True
        return hint_letter, ""

    def check_win(self):
        """
        Checks if the player has won (all letters in secret_word have been guessed).
        """
        for char in self.secret_word:
            if char not in self.guessed_letters:
                return False
        return True

    def check_loss(self):
        """
        Checks if the player has lost (wrong guesses reached max).
        """
        return self.wrong_guesses_count >= self.max_wrong_guesses
