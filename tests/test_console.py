#!/usr/bin/python3
"""
This module contains unit tests for the console.
"""
import unittest
import os
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand
from models import storage
from models.state import State


class TestConsole(unittest.TestCase):
    """Test cases for the console."""

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_create_with_parameters(self):
        """Test create command with parameters."""
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd('create State name="California"')
            state_id = f.getvalue().strip()
            self.assertTrue(len(state_id) > 0)
            
            key = "State.{}".format(state_id)
            self.assertIn(key, storage.all())
            state = storage.all()[key]
            self.assertEqual(state.name, "California")

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_create_with_underscore(self):
        """Test create command with underscore in string."""
        with patch('sys.stdout', new=StringIO()) as f:
            HBNBCommand().onecmd('create State name="New_York"')
            state_id = f.getvalue().strip()
            
            key = "State.{}".format(state_id)
            state = storage.all()[key]
            self.assertEqual(state.name, "New York")

    @unittest.skipIf(os.getenv('HBNB_TYPE_STORAGE') == 'db',
                     "Testing FileStorage")
    def test_create_with_numbers(self):
        """Test create command with integer and float parameters."""
        with patch('sys.stdout', new=StringIO()) as f:
            cmd = 'create Place city_id="0001" user_id="0001" name="House" number_rooms=4 latitude=37.77'
            HBNBCommand().onecmd(cmd)
            place_id = f.getvalue().strip()
            
            key = "Place.{}".format(place_id)
            place = storage.all()[key]
            self.assertEqual(place.number_rooms, 4)
            self.assertEqual(place.latitude, 37.77)


if __name__ == '__main__':
    unittest.main()
