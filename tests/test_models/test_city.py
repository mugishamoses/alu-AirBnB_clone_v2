#!/usr/bin/python3
"""
This module contains unit tests for the City class.
"""
import unittest
import os
from models.city import City


class TestCity(unittest.TestCase):
    """Test cases for the City class."""

    def test_instantiation(self):
        """Test that City is properly instantiated."""
        city = City()
        self.assertIsInstance(city, City)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_attributes(self):
        """Test City attributes for FileStorage."""
        city = City()
        self.assertTrue(hasattr(city, 'name'))
        self.assertTrue(hasattr(city, 'state_id'))


if __name__ == '__main__':
    unittest.main()
