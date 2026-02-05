#!/usr/bin/python3
"""
Test script for FileStorage functionality.
This demonstrates the console create command with parameters.
"""
import sys
import os

# Ensure SQLAlchemy is available
try:
    import sqlalchemy
    print("SQLAlchemy version:", sqlalchemy.__version__)
except ImportError:
    print("ERROR: SQLAlchemy is not installed.")
    print("Please install dependencies:")
    print("  pip3 install -r requirements.txt")
    print("Or using apt:")
    print("  sudo apt install python3-sqlalchemy python3-mysqldb")
    sys.exit(1)

# Test imports
try:
    from models import storage
    from models.state import State
    from models.city import City
    from models.user import User
    from models.place import Place
    print("✓ All models imported successfully")
except Exception as e:
    print("ERROR importing models:", e)
    sys.exit(1)

# Test FileStorage
print("\n=== Testing FileStorage ===")
print("Storage type:", type(storage).__name__)

# Test create State
state = State(name="California")
state.save()
print("✓ Created State:", state.id, state.name)

# Test create City
city = City(state_id=state.id, name="San Francisco")
city.save()
print("✓ Created City:", city.id, city.name)

# Test all with filter
all_states = storage.all(State)
print("✓ All States count:", len(all_states))

# Test delete
storage.delete(city)
storage.save()
print("✓ Deleted City")

print("\n=== All tests passed! ===")
