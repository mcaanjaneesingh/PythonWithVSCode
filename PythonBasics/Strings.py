    #string in python
string1="Python is a programming language"
print(string1)
#string indexing
print(string1[0])   
print(string1[1])
#string slicing
print(string1[0:6]) 
print(string1[7:9])
#string length
print(len(string1)) 
#string concatenation
string2=" and it is easy to learn"
print(string1 + string2)    
#string methods
print(string1.lower()) 
print(string1.upper())  
print(string1.replace("Python", "Java"))
print(string1.split(" ")) 
print(string1.find("programming"))  
#string formatting

name = "Alice"
age = 30
formatted_string = f"My name is {name} and I am {age} years old."
print(formatted_string)
#string iteration
for char in string1:
    print(char, end=' ')
#string in python
string3 = "Hello, World!"
print("\n" + string3)
#casefolding
print(string3.casefold())
#string comparison
string4 = "hello, world!"
print(string3 == string4)  # False
print(string3.lower() == string4)   
# True
#string escape characters
string5 = "Hello\nWorld!\tThis is a string with escape characters."
print(string5)
#find method
print(string1.find("programming"))  # Returns the index of the first occurrence
#count method
print(string1.count("a"))  # Counts the occurrences of 'a'
#strip method
string6 = "   Hello, World!   "
print(string6.strip())  # Removes leading and trailing whitespace
#string join method
list_of_strings = ["Python", "is", "fun"]
joined_string = " ".join(list_of_strings)
print(joined_string)
#string split method
split_string = string1.split(" ")
print(split_string) 
#string replace method
print(string1.replace("Python", "Java"))  # Replaces 'Python' with 'Java'
#string startswith and endswith
print(string1.startswith("Python"))  # True
print(string1.endswith("learn"))  # False
#string isdigit and isalpha
print("12345".isdigit())  # True    
print("Python".isalpha())  # True
#string isalnum
print("Python123".isalnum())
# True
print("Python 123".isalnum())  # False, contains space
#string isspace
print("   ".isspace())  # True, only whitespace
print("Python".isspace())  # False, contains non-whitespace characters
#string title method
print(string1.title())  # Capitalizes the first letter of each word
#string swapcase method
print(string1.swapcase())  # Swaps case of all characters

print(string1.lstrip())  # Removes leading whitespace


