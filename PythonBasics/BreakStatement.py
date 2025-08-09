#use of break statement in Python
# This file demonstrates how to use the break statement in loops.
mystring = "Hello, World!"  # Define a string to iterate over   
for char in mystring:  # Loop through each character in the string
    if char == 'r':
        break  # Exit the loop if a space character is encountered
    print(char, end='')

mynewStrinng= "Hello, World!"  # Define another string to iterate over
for char in mynewStrinng:  # Loop through each character in the string
    if char == 'w':
        continue;  # Exit the loop if a space character is encountered
    print(char, end='')  # Print the character if it is not 'w'

print("\nEnd of the program")  # Print a message indicating the end of the program  
    