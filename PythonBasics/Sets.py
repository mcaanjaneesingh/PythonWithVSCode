#create a set in Python
my_set = {1, 2, 3, 4, 5}
print(my_set)  # Output: {1, 2, 3, 4, 5}    
# Set indexing (not supported, will raise an error)
# print(my_set[0])  # Uncommenting this line will raise a TypeError
# Set length    
print(len(my_set))  # Output: 5
# Set methods
my_set.add(6)  # Add an element to the set
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}
my_set.remove(3)  # Remove an element from the set
print(my_set)  # Output: {1, 2, 4, 5, 6}
my_set.discard(4)  # Discard an element (does not raise an error if not found)
print(my_set)
# Output: {1, 2, 5, 6}
my_set.pop()  # Remove and return an arbitrary element
print(my_set)  # Output: {2, 5, 6} (the popped element is not guaranteed)
# Set union and intersection
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print(union_set)  # Output: {1, 2, 3, 4, 5}
intersection_set = set1.intersection(set2)
print(intersection_set)  # Output: {3}
# Set difference
difference_set = set1.difference(set2)
print(difference_set)  # Output: {1, 2}
# Set symmetric difference
symmetric_difference_set = set1.symmetric_difference(set2)
print(symmetric_difference_set)

# Output: {1, 2, 4, 5}
# Set comprehension
squared_set = {x**2 for x in range(5)}
print(squared_set)  # Output: {0, 1, 4, 9, 16}
# Check if a set is a subset or superset
set3 = {1, 2}
set4 = {1, 2, 3, 4, 5}
print(set3.issubset(set4))  # Output: True (set3 is a subset of set4)
print(set4.issuperset(set3))  # Output: True (set4 is a superset of set3)
# Set iteration
for item in my_set:
    print(item, end=' ')  # Output: 2 5 6 (the order may vary)
# Set clear method
my_set.clear()  # Remove all elements from the set
print(my_set)  # Output: set() (empty set)
# Set comparison
set5 = {1, 2, 3}
set6 = {3, 2, 1}
print(set5 == set6)
# Output: True (sets are equal regardless of order)
# Set frozen set (immutable set)
frozen_set = frozenset([1, 2, 3])

