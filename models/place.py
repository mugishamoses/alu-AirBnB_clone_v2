#!/usr/bin/python3
"""
This module defines the Place class.
"""
from models.base_model import BaseModel, Base
from sqlalchemy import Column, String, Integer, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
import os

place_amenity = Table('place_amenity', Base.metadata,
    Column('place_id', String(60), ForeignKey('places.id'), 
           primary_key=True, nullable=False),
    Column('amenity_id', String(60), ForeignKey('amenities.id'), 
           primary_key=True, nullable=False)
)


class Place(BaseModel, Base):
    """Place class that represents a place in the database."""
    
    __tablename__ = 'places'
    city_id = Column(String(60), ForeignKey('cities.id'), nullable=False)
    user_id = Column(String(60), ForeignKey('users.id'), nullable=False)
    name = Column(String(128), nullable=False)
    description = Column(String(1024), nullable=True)
    number_rooms = Column(Integer, nullable=False, default=0)
    number_bathrooms = Column(Integer, nullable=False, default=0)
    max_guest = Column(Integer, nullable=False, default=0)
    price_by_night = Column(Integer, nullable=False, default=0)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    reviews = relationship("Review", backref="place", cascade="all, delete-orphan")
    amenity_ids = []

    if os.getenv('HBNB_TYPE_STORAGE') == 'db':
        amenities = relationship("Amenity", secondary=place_amenity, 
                                viewonly=False, back_populates="place_amenities")
    else:
        @property
        def reviews(self):
            """Getter for FileStorage to return list of Review instances."""
            from models import storage
            from models.review import Review
            return [review for review in storage.all(Review).values() 
                    if review.place_id == self.id]

        @property
        def amenities(self):
            """Getter for FileStorage to return list of Amenity instances."""
            from models import storage
            from models.amenity import Amenity
            amenity_list = []
            for amenity_id in self.amenity_ids:
                key = "Amenity.{}".format(amenity_id)
                if key in storage.all(Amenity):
                    amenity_list.append(storage.all(Amenity)[key])
            return amenity_list

        @amenities.setter
        def amenities(self, obj):
            """Setter for FileStorage to add Amenity.id to amenity_ids."""
            from models.amenity import Amenity
            if isinstance(obj, Amenity):
                self.amenity_ids.append(obj.id)
