# Static methods = A method that belongs to a class rather than any object from that class (instance)
#                  Usually used for general utility functions

# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    # get_info is an instance method: each object we create from this class
    # will have their own get_info method
    # to call an instance method, we have to access one of the
    # instances of the class in order to use it
    def get_info(self):
        return f"{self.name}: {self.position}"



    # static methods do NOT have self as first argument
    # we are not working with any objects created from this class
    # we DON'T need to rely on objects to use this method
    # static methods belong to the class, NOT any object created from the class
    @staticmethod
    def is_valid_position(position):
        valid_positions = ["Manager", "Cashier", "Cook", "Janitor"]
        return position in valid_positions


# INSTANCE METHODS

employee1 = Employee("Eugene", "Manager")
employee2 = Employee("Squidward", "Cashier")
employee3 = Employee("Spongebob", "Cook")


# for an instance method, you access an object then call the instance method.
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())




# STATIC METHODS

# To use a static method, use the name of the class
# rather than any object created from the class
print(Employee.is_valid_position("Cook"))



