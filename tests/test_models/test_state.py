#!/usr/bin/python3
"""
This module contains unit tests for the State class.
"""
import unittest
import os
from models.state import State


class TestState(unittest.TestCase):
    """Test cases for the State class."""

    def test_instantiation(self):
        """Test that State is properly instantiated."""
        state = State()
        self.assertIsInstance(state, State)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_name_attribute(self):
        """Test State name attribute for FileStorage."""
        state = State()
        self.assertTrue(hasattr(state, 'name'))


if __name__ == '__main__':
    unittest.main()
