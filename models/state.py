#!/usr/bin/python3
"""
This module defines the State class.
"""
from models.base_model import BaseModel, Base
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
import os


class State(BaseModel, Base):
    """State class that represents a state in the database."""
    
    __tablename__ = 'states'
    name = Column(String(128), nullable=False)
    cities = relationship("City", backref="state", cascade="all, delete-orphan")

    if os.getenv('HBNB_TYPE_STORAGE') != 'db':
        @property
        def cities(self):
            """Getter for FileStorage to return list of City instances."""
            from models import storage
            from models.city import City
            return [city for city in storage.all(City).values() 
                    if city.state_id == self.id]
