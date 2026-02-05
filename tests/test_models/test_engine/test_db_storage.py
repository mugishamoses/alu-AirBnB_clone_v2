#!/usr/bin/python3
"""
This module contains unit tests for the DBStorage class.
"""
import unittest
import os
from models.engine.db_storage import DBStorage


class TestDBStorage(unittest.TestCase):
    """Test cases for the DBStorage class."""

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') != 'db',
                     "Testing DBStorage")
    def test_all(self):
        """Test all method."""
        storage = DBStorage()
        storage.reload()
        self.assertIsInstance(storage.all(), dict)


if __name__ == '__main__':
    unittest.main()
