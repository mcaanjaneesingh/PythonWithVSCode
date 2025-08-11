#tuples in python
# Tuples are immutable sequences in Python, used to store multiple items in a single variable.
# They are defined by enclosing the items in parentheses, separated by commas.
# Example of creating a tuple
my_tuple = (1, 2, 3, 'hello', 4.5)
# Accessing elements in a tuple
print(my_tuple[0])  # Output: 1
print(my_tuple[3])  # Output: hello
# Tuples can contain mixed data types, including integers, strings, and floats.
# Tuples are often used to return multiple values from a function.
# Example of a function returning a tuple
def get_coordinates():
    return (10.0, 20.0)
# Using the function to get coordinates
coordinates = get_coordinates()
print(coordinates)

# Tuples can also be used to store related data, such as a person's name and age.
person = ('Alice', 30)
print(f"Name: {person[0]}, Age: {person[1]}")
# Tuples are immutable, meaning their elements cannot be changed after creation.
# Attempting to change an element will raise a TypeError.
# Example of trying to modify a tuple (this will raise an error)
# my_tuple[0] = 10  # Uncommenting this line will raise TypeError
# Tuples can be unpacked into variables for easier access to their elements.
x, y = (5, 10)
print(f"x: {x}, y: {y}")
# Tuples can be nested, meaning a tuple can contain other tuples.
nested_tuple = (1, (2, 3), (4, 5))
print(nested_tuple[1])  # Output: (2, 3)
# Tuples can be used as keys in dictionaries because they are immutable.
my_dict = {('key1', 'key2'): 'value'}
print(my_dict[('key1', 'key2')])
# Tuples can be concatenated and repeated.
tuple1 = (1, 2)
tuple2 = (3, 4)
combined_tuple = tuple1 + tuple2
print(combined_tuple)
# Repeating a tuple
repeated_tuple = tuple1 * 3
print(repeated_tuple)
# Tuples can be iterated over using loops.
for item in my_tuple:
    print(item) 
# Tuples can be converted to lists if mutability is needed.
def tuple_to_list(t):
    """Convert a tuple to a list."""
    return list(t)
# Example of converting a tuple to a list
my_list = tuple_to_list(my_tuple)
print(my_list)
#slicing in tuples
def slice_tuple(t, start, end):
    """Return a slice of the tuple from start to end index."""
    return t[start:end] 
# Example of slicing a tuple
sliced_tuple = slice_tuple(my_tuple, 1, 4)
print(sliced_tuple)  # Output: (2, 3, 'hello')
# Tuples can be used in various applications such as data storage, function arguments, and more.
# They are a fundamental data structure in Python and are widely used in programming.
# Function to demonstrate tuple usage in error handling
def handle_error():
    """Function to demonstrate tuple usage in error handling."""

    try:
        # Simulating an operation that may raise an error
        result = 10 / 0  # This will raise a ZeroDivisionError
    except ZeroDivisionError as e:
        # Returning a tuple with the error message and a custom message
        return ("Error occurred", str(e))
# Example of using the error handling function