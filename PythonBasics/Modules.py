#squrt() function in Python
import math as m
def calculate_square_root(number):
    """Function to calculate the square root of a number."""
    if number < 0:
        return "Error: Cannot calculate square root of a negative number."  
    return m.sqrt(number)
# Example usage
result = calculate_square_root(-1)
print(result)

print (m.ceil(4.2))  # Output: 5
print (m.floor(4.8))  # Output: 4
