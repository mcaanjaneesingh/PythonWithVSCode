#required function arguments
def Area(l,b):
    print("Area of rectangle is ",l*b)
Area(5,10)

#keyword arguments
def Area(l, b):
    print("Area of rectangle is ", l * b)
Area(b=10, l=5) 
#default arguments
def Area(l=1, b=1):
    print("Area of rectangle is ", l * b)   
Area()  # Uses default values
Area(5)
Area(5, 10)  # Uses provided values

#variable length arguments
def Area(*args):
    if len(args) == 2:
        print("Area of rectangle is ", args[0] * args[1])
    elif len(args) == 1:
        print("Area of square is ", args[0] * args[0])
    else:
        print("Invalid number of arguments")
Area(5, 10)  # Rectangle
Area(5)  # Square
#function with return value
def Area(l, b):
    """Function to calculate the area of a rectangle."""
    return l * b
result = Area(5, 10)
print(f"The area is: {result}")
#function with docstring
def Area(l, b):
    """Function to calculate the area of a rectangle."""
    return l * b
result = Area(5, 10)
print(f"The area is: {result}")
#function with multiple return values
def calculate(l, b):
    """Function to calculate area and perimeter of a rectangle."""
    area = l * b
    perimeter = 2 * (l + b)
    return area, perimeter
area, perimeter = calculate(5, 10)
print(f"The area is: {area}, The perimeter is: {perimeter}")
#function with list as argument
def print_list_elements(lst):
    """Function to print elements of a list."""
    for element in lst:
        print(f"Element: {element}")
print_list_elements([1, 2, 3, 4, 5])
#function with dictionary as argument
def print_dict_elements(dct):
    """Function to print key-value pairs of a dictionary."""
    for key, value in dct.items():
        print(f"Key: {key}, Value: {value}")
print_dict_elements({'a': 1, 'b': 2, 'c': 3})
#function with lambda expression
multiply = lambda x, y: x * y
result = multiply(5, 10)
print(f"The product is: {result}")
#function with nested function      
def outer_function(x):
    """Outer function that contains a nested function."""
    def inner_function(y):
        """Inner function that adds x and y."""
        return x + y
    return inner_function
add_five = outer_function(5)
result = add_five(10)
print(f"The result is: {result}")
#function with recursion
def factorial(n):
    """Function to calculate factorial of a number using recursion."""  
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1) 
result = factorial(5)
print(f"The factorial is: {result}")
#function with error handling
def safe_divide(a, b):
    """Function to safely divide two numbers."""
    try:
        return a / b
    except ZeroDivisionError as e:
        return f"Error: Division by zero is not allowed.{str(e)}"
result = safe_divide(10, 2)
print(f"The result is: {result}")
result = safe_divide(10, 0)
print(result)
#function with type hints
def add_numbers(a: int, b: int) -> int:
    """Function to add two numbers with type hints."""
    return a + b
result = add_numbers(5,10)
print(f"The sum is: {result}")
#function with variable scope
def outer_function():
    """Outer function with a nested inner function."""
    x = "Hello from outer function"
    def inner_function():
        """Inner function that accesses outer function's variable."""
        print("Inner is called",x)
    inner_function()
outer_function()
#function with global variable
global_var = "I am a global variable"
def print_global_var():
    """Function to print a global variable."""
    global global_var
    print(f"Global variable: {global_var}")
print_global_var()
#function with nonlocal variable
def outer_function():
    """Outer function with a nonlocal variable."""
    x = "Hello from outer function"
    def inner_function():
        """Inner function that modifies outer function's variable."""
        nonlocal x
        x = "Hello from inner function"
        print(f"Inner function: {x}")
    inner_function()
    print(f"Outer function: {x}")
outer_function()
#function with unpacking arguments
def unpack_args(*args):
    """Function to unpack variable length arguments."""
    for arg in args:
        print(f"Argument: {arg}")
unpack_args(1, 2, 3, 4, 5)
def unpack_kwargs(**kwargs):
    """Function to unpack keyword arguments."""
    for key, value in kwargs.items():
        print(f"Key: {key}, Value: {value}")    
unpack_kwargs(name="Alice", age=30, city="New York")
def unpack_args_and_kwargs(*args, **kwargs):
    """Function to unpack both variable length and keyword arguments."""
    print("Positional arguments:")
    for arg in args:
        print(f"Argument: {arg}")
    print("Keyword arguments:")
    for key, value in kwargs.items():
        print(f"Key: {key}, Value: {value}")
unpack_args_and_kwargs(1, 2, name="Alice", age=30)


