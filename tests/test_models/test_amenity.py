#!/usr/bin/python3
"""
This module contains unit tests for the Amenity class.
"""
import unittest
import os
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Test cases for the Amenity class."""

    def test_instantiation(self):
        """Test that Amenity is properly instantiated."""
        amenity = Amenity()
        self.assertIsInstance(amenity, Amenity)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_name_attribute(self):
        """Test Amenity name attribute for FileStorage."""
        amenity = Amenity()
        self.assertTrue(hasattr(amenity, 'name'))


if __name__ == '__main__':
    unittest.main()
