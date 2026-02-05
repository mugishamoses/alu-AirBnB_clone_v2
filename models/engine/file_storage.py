#!/usr/bin/python3
"""
This module defines the FileStorage class.
"""
import json


class FileStorage:
    """FileStorage class for serializing and deserializing objects."""
    
    __file_path = "file.json"
    __objects = {}

    def all(self, cls=None):
        """Return dictionary of all objects or filtered by class."""
        if cls is None:
            return FileStorage.__objects
        else:
            filtered_dict = {}
            for key, value in FileStorage.__objects.items():
                if isinstance(value, cls):
                    filtered_dict[key] = value
            return filtered_dict

    def new(self, obj):
        """Add object to __objects dictionary."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to JSON file."""
        obj_dict = {}
        for key, value in FileStorage.__objects.items():
            obj_dict[key] = value.to_dict()
        with open(FileStorage.__file_path, 'w') as f:
            json.dump(obj_dict, f)

    def delete(self, obj=None):
        """Delete obj from __objects if it exists."""
        if obj is not None:
            key = "{}.{}".format(obj.__class__.__name__, obj.id)
            if key in FileStorage.__objects:
                del FileStorage.__objects[key]

    def reload(self):
        """Deserialize JSON file to __objects."""
        try:
            with open(FileStorage.__file_path, 'r') as f:
                obj_dict = json.load(f)
                for key, value in obj_dict.items():
                    class_name = value['__class__']
                    del value['__class__']
                    module = __import__('models.' + class_name.lower(), 
                                       fromlist=[class_name])
                    cls = getattr(module, class_name)
                    self.new(cls(**value))
        except FileNotFoundError:
            pass
