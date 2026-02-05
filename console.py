#!/usr/bin/python3
"""
This module defines the HBNBCommand class for the console.
"""
import cmd
import re
from models import storage
from models.base_model import BaseModel
from models.state import State
from models.city import City
from models.user import User
from models.place import Place
from models.review import Review
from models.amenity import Amenity


class HBNBCommand(cmd.Cmd):
    """Command interpreter for the AirBnB clone project."""
    
    prompt = "(hbnb) "
    classes = {
        'BaseModel': BaseModel,
        'State': State,
        'City': City,
        'User': User,
        'Place': Place,
        'Review': Review,
        'Amenity': Amenity
    }

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program."""
        print()
        return True

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_create(self, arg):
        """Create a new instance of a class with optional parameters."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        
        class_name = args[0]
        if class_name not in self.classes:
            print("** class doesn't exist **")
            return
        
        # Create instance with parameters
        kwargs = {}
        for param in args[1:]:
            if '=' not in param:
                continue
            
            key, value = param.split('=', 1)
            
            # Parse string values
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
                value = value.replace('_', ' ')
                value = value.replace('\\"', '"')
                kwargs[key] = value
            # Parse float values
            elif '.' in value:
                try:
                    kwargs[key] = float(value)
                except ValueError:
                    continue
            # Parse integer values
            else:
                try:
                    kwargs[key] = int(value)
                except ValueError:
                    continue
        
        new_instance = self.classes[class_name](**kwargs)
        new_instance.save()
        print(new_instance.id)

    def do_show(self, arg):
        """Show string representation of an instance."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        if key not in storage.all():
            print("** no instance found **")
        else:
            print(storage.all()[key])

    def do_destroy(self, arg):
        """Delete an instance based on class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        if key not in storage.all():
            print("** no instance found **")
        else:
            obj = storage.all()[key]
            storage.delete(obj)
            storage.save()

    def do_all(self, arg):
        """Print string representation of all instances."""
        args = arg.split()
        obj_list = []
        
        if args:
            if args[0] not in self.classes:
                print("** class doesn't exist **")
                return
            for key, value in storage.all(self.classes[args[0]]).items():
                obj_list.append(str(value))
        else:
            for key, value in storage.all().items():
                obj_list.append(str(value))
        
        print(obj_list)

    def do_update(self, arg):
        """Update an instance based on class name and id."""
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        if args[0] not in self.classes:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        if key not in storage.all():
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        
        obj = storage.all()[key]
        attr_name = args[2]
        attr_value = args[3].strip('"')
        
        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            setattr(obj, attr_name, attr_type(attr_value))
        else:
            setattr(obj, attr_name, attr_value)
        
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()
