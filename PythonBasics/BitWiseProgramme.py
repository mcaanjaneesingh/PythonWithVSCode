#bitwise operators in Python
a=5  # 0101 in binary
b=3  # 0011 in binary
res=0
# AND operator
res=a&b # 0001 in binary, which is 1 in decimal
print("AND operator result:", res)  # Output: 1
# OR operator
res=a|b # 0111 in binary, which is 7 in decimal
print("OR operator result:", res)  # Output: 7
# XOR operator
res=a^b # 0110 in binary, which is 6 in decimal 
print("XOR operator result:", res)  # Output: 6
# NOT operator
res=~a # 1010 in binary, which is -6 in decimal (two's complement)  
print("NOT operator result:", res)  # Output: -6
# Left Shift operator
res=a<<1 # 1010 in binary, which is 10 in decimal   
print("Left Shift operator result:", res)  # Output: 10
# Right Shift operator
res=a>>1 # 0010 in binary, which is 2 in decimal   
print("Right Shift operator result:", res)  # Output: 2 
# Bitwise NOT operator
res=~b
# 1100 in binary, which is -4 in decimal (two's complement)
print("Bitwise NOT operator result:", res)  # Output: -4