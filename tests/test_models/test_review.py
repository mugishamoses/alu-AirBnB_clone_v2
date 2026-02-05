#!/usr/bin/python3
"""
This module contains unit tests for the Review class.
"""
import unittest
import os
from models.review import Review


class TestReview(unittest.TestCase):
    """Test cases for the Review class."""

    def test_instantiation(self):
        """Test that Review is properly instantiated."""
        review = Review()
        self.assertIsInstance(review, Review)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_attributes(self):
        """Test Review attributes for FileStorage."""
        review = Review()
        self.assertTrue(hasattr(review, 'text'))
        self.assertTrue(hasattr(review, 'place_id'))
        self.assertTrue(hasattr(review, 'user_id'))


if __name__ == '__main__':
    unittest.main()
