import unittest
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.game_logic import HangmanGame

class TestHangmanGame(unittest.TestCase):
    
    def setUp(self):
        self.game = HangmanGame("Python", max_wrong_guesses=6)
        
    def test_correct_guess(self):
        result = self.game.guess("p")
        self.assertTrue(result)
        self.assertIn("p", self.game.guessed_letters)

    def test_incorrect_guess(self):
        result = self.game.guess("z")
        self.assertFalse(result)
        self.assertIn("z", self.game.wrong_guessed_letters)
        self.assertEqual(self.game.wrong_guesses_count, 1)

    def test_duplicate_guess(self):
        self.game.guess("y")
        is_valid, _ = self.game.is_valid_input("y")
        self.assertFalse(is_valid)

    def test_win_condition(self):
        for letter in "python":
            self.game.guess(letter)
        self.assertTrue(self.game.check_win())

    def test_loss_condition(self):
        wrong_letters = ["a", "b", "c", "d", "e", "f"]
        for letter in wrong_letters:
            self.game.guess(letter)
        self.assertTrue(self.game.check_loss())

if __name__ == '__main__':
    unittest.main()
