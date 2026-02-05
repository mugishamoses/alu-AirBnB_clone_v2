#!/usr/bin/python3
"""
This module contains unit tests for the FileStorage class.
"""
import unittest
import os
from models.engine.file_storage import FileStorage
from models.state import State


class TestFileStorage(unittest.TestCase):
    """Test cases for the FileStorage class."""

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_all(self):
        """Test all method."""
        storage = FileStorage()
        self.assertIsInstance(storage.all(), dict)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_all_with_class(self):
        """Test all method with class filter."""
        storage = FileStorage()
        result = storage.all(State)
        self.assertIsInstance(result, dict)

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_delete(self):
        """Test delete method."""
        storage = FileStorage()
        state = State()
        state.name = "California"
        storage.new(state)
        storage.save()
        storage.delete(state)
        key = "State.{}".format(state.id)
        self.assertNotIn(key, storage.all())


if __name__ == '__main__':
    unittest.main()
