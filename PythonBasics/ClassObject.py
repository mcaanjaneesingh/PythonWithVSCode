#class and object in python
class Dog:
    """A simple class representing a dog."""
    def __init__(self, name, age):
        """Initialize the dog's name and age."""
        self.name = name
        self.age = age
    def bark(self):
        """Method for the dog to bark."""
        return f"{self.name} says Woof!"
    def get_age(self):
        """Method to get the dog's age."""
        return self.age
    def set_age(self, age):
        """Method to set the dog's age."""
        self.age = age
# Create an instance of the Dog class
my_dog = Dog("Buddy", 3)
# Call methods on the Dog instance
print(my_dog.bark())
print(f"My dog's age is: {my_dog.get_age()}")
my_dog.set_age(4)
print(f"My dog's new age is: {my_dog.get_age()}")
