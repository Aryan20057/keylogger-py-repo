import unittest
from unittest.mock import MagicMock, patch
import tkinter as tk
from pynput.keyboard import Key

# Assuming your main file is named 'monitor.py'
from keylogger import ProfessionalActivityLogger

class TestActivityLogger(unittest.TestCase):
    def setUp(self):
        """Initializes a headless version of the GUI for testing."""
        self.root = tk.Tk()
        self.app = ProfessionalActivityLogger(self.root)
        self.app.is_logging = True # Simulate that 'Start' was clicked

    def tearDown(self):
        """Destroys the GUI after each test."""
        self.root.destroy()

    def test_key_formatting_alphanumeric(self):
        """Tests if standard characters (a, b, c) are returned as is."""
        mock_key = MagicMock()
        mock_key.char = 'k'
        result = self.app._format_key(mock_key)
        self.assertEqual(result, 'k')

    def test_key_formatting_special(self):
        """Tests if special keys like Space are formatted correctly."""
        result = self.app._format_key(Key.space)
        self.assertEqual(result, " ")

    def test_buffer_storage(self):
        """Tests if the on_press event actually adds data to the buffer."""
        mock_key = MagicMock()
        mock_key.char = 'x'
        self.app.on_press(mock_key)
        self.assertEqual(self.app.buffer, 'x')

if __name__ == "__main__":
    unittest.main()