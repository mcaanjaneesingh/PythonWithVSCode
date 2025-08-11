#Dictionary in python
# A dictionary is a collection of key-value pairs.
# It is unordered, changeable, and indexed.
# Keys must be unique and immutable (strings, numbers, or tuples).
# Example of creating a dictionary

my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}   
# Accessing values in a dictionary
print(my_dict["name"])  # Output: Alice
print(my_dict.get("age"))  # Output: 30
# Adding a new key-value pair
my_dict["job"] = "Engineer"
# Removing a key-value pair
del my_dict["city"]
# Iterating through a dictionary
for key, value in my_dict.items():
    print(f"{key}: {value}")
# Function to safely divide two numbers and show the actual error message
def safe_divide(a, b):
    """Function to safely divide two numbers and show the actual error message."""
    try:
        return a / b
    except ZeroDivisionError as e:
        return f"Error: {str(e)}"
# Example usage of the safe_divide function
result = safe_divide(10, 0)
print(result)  # Output: Error: division by zero
result = safe_divide(10, 2)
print(result)  # Output: 5.0



#print all the values of python dictionary methods
print(dir(my_dict))
# Output: List of all methods available for dictionary objects
# Example of using dictionary methods
print(my_dict.keys())  # Output: dict_keys(['name', 'age', 'job'])
print(my_dict.values())  # Output: dict_values(['Alice', 30, 'Engineer'])
print(my_dict.items())  # Output: dict_items([('name', 'Alice'), ('age', 30), ('job', 'Engineer')]) 

#add items in dictionary
my_dict.update({"country": "USA", "hobby": "Reading"})
print(my_dict)  # Output: Updated dictionary with new key-value pairs
my_dict["country"] = "Canada"  # Update existing key
print(my_dict)  # Output: Updated dictionary with modified value for 'country'
#delete items in dictionary
del my_dict["hobby"]  # Remove a key-value pair
print(my_dict)  # Output: Dictionary after deletion of 'hobby'
my_dict.pop("age")
print(my_dict)  # Output: Dictionary after popping 'age'
# Clear the dictionary
my_dict.clear()  # Remove all items from the dictionary
print(my_dict)  # Output: {}
# Check if a key exists in the dictionary
print("name" in my_dict)  # Output: False (since the dictionary is now empty)
# Recreate the dictionary for further operations
my_dict = {
    "name": "Alice",
    "age": 30, 
    "city": "New York"
}
# Copy the dictionary
my_dict_copy = my_dict.copy()  # Create a shallow copy of the dictionary    
print(my_dict_copy)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}
# Nested dictionaries
nested_dict = {
    "person": {
        "name": "Bob",
        "age": 25,
        "address": {
            "city": "Los Angeles",  
            "state": "CA"
        }
    }
}
# Accessing nested dictionary values    
print(nested_dict["person"]["name"])  # Output: Bob
print(nested_dict["person"]["address"]["city"])  # Output: Los Angeles
# Merging dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
merged_dict = {**dict1, **dict2}
print(merged_dict)  # Output: {'a': 1, 'b': 3, 'c': 4} (note that 'b' from dict2 overwrites 'b' from dict1)

#length of dictionary
print(len(my_dict))  # Output: 3 (number of key-value pairs in the dictionary)
# Dictionary comprehension
squared_dict = {x: x**2 for x in range(5)}
print(squared_dict)  # Output: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
#multi dimensional dictionary
multi_dim_dict = {
    "students": {
        "Alice": {"age": 20, "grade": "A"},
        "Bob": {"age": 22, "grade": "B"}
    },
    "courses": {
        "Python": {"duration": "3 months", "level": "Beginner"},
        "Data Science": {"duration": "6 months", "level": "Intermediate"}
    }
}
# Accessing multi-dimensional dictionary values
print(multi_dim_dict["students"]["Alice"]["age"])
# Output: 20
print(multi_dim_dict["courses"]["Python"]["level"])
# Output: Beginner

