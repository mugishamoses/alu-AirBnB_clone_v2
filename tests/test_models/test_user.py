#!/usr/bin/python3
"""
This module contains unit tests for the User class.
"""
import unittest
import os
from models.user import User


class TestUser(unittest.TestCase):
    """Test cases for the User class."""

    def test_instantiation(self):
        """Test that User is properly instantiated."""
        user = User()
        self.assertIsInstance(user, User)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_attributes(self):
        """Test User attributes for FileStorage."""
        user = User()
        self.assertTrue(hasattr(user, 'email'))
        self.assertTrue(hasattr(user, 'password'))
        self.assertTrue(hasattr(user, 'first_name'))
        self.assertTrue(hasattr(user, 'last_name'))


if __name__ == '__main__':
    unittest.main()
