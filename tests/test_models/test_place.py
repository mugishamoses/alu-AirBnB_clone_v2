#!/usr/bin/python3
"""
This module contains unit tests for the Place class.
"""
import unittest
import os
from models.place import Place


class TestPlace(unittest.TestCase):
    """Test cases for the Place class."""

    def test_instantiation(self):
        """Test that Place is properly instantiated."""
        place = Place()
        self.assertIsInstance(place, Place)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_attributes(self):
        """Test Place attributes for FileStorage."""
        place = Place()
        self.assertTrue(hasattr(place, 'city_id'))
        self.assertTrue(hasattr(place, 'user_id'))
        self.assertTrue(hasattr(place, 'name'))


if __name__ == '__main__':
    unittest.main()
