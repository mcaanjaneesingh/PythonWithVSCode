#create a python list
my_list = [1, 2, 3, 4, 5]
print(my_list)  # Output: [1, 2, 3, 4, 5]
#list indexing
print(my_list[0])
print(my_list[1])  # Output: 2
#list slicing
print(my_list[0:3])  # Output: [1, 2, 3]
#list length
print(len(my_list))
#list concatenation
my_list2 = [6, 7, 8]
print(my_list + my_list2)
# Output: [1, 2, 3, 4, 5, 6, 7, 8]
#list methods
my_list.append(6)  # Add an element to the end of the list
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]
my_list.remove(3)  # Remove the first occurrence of an element
print(my_list)  # Output: [1, 2, 4, 5, 6]
my_list.pop()  # Remove and return the last element
print(my_list)  # Output: [1, 2, 4, 5]
my_list.sort()

#Example of tupple
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)  # Output: (1, 2, 3, 4, 5)
#tuple indexing
print(my_tuple[0])
print(my_tuple[1])  # Output: 2
#tuple slicing
print(my_tuple[0:3])  # Output: (1, 2, 3)
#tuple length
print(len(my_tuple))
#tuple concatenation
my_tuple2 = (6, 7, 8)
print(my_tuple + my_tuple2)
# Output: (1, 2, 3, 4, 5, 6, 7, 8)
#tuple methods
print(my_tuple.index(3))  # Output: 2 (index of the first occurrence of 3)
print(my_tuple.count(2))  # Output: 1 (count of occurrences of 2)
# Note: Tuples are immutable, so you cannot add or remove elements like lists
print(my_list)  # Output: [1, 2, 4, 5]
print(my_tuple)  # Output: (1, 2, 3, 4, 5)
print(my_tuple.count(2))  # Output: 1 (count of occurrences of 2)
