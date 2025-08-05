# Python Array Module Examples
# -----------------------------
# The array module provides an array data structure that stores elements of the same type.
# Arrays are more memory-efficient than Python lists for numeric data.

import array

# ----------------------------------------------------------
# 1. Declaring an Array
# Syntax: array.array(typecode, [initializer_elements])
# typecode examples:
# 'i' = signed int
# 'I' = unsigned int
# 'f' = float
# 'd' = double (float64)
# 'b' = signed char
# 'B' = unsigned char
# ----------------------------------------------------------

# Example 1: Integer Array
numbers = array.array('i', [10, 20, 30, 40])
print("Integer Array:", numbers)
print("First element:", numbers[0])
print("Type of array:", type(numbers))

print("\n" + "-"*50 + "\n")

# Example 2: Float Array
prices = array.array('f', [10.5, 20.75, 30.12])
print("Float Array:", prices)
for value in prices:
    print("Value:", value)

print("\n" + "-"*50 + "\n")

# Example 3: Adding and Removing Elements
numbers = array.array('i', [1, 2, 3])

numbers.append(4)       # Add at the end
numbers.insert(1, 10)   # Insert at index 1
numbers.remove(2)       # Remove first occurrence of 2
numbers.pop()           # Remove last element

print("Modified Array:", numbers)

print("\n" + "-"*50 + "\n")

# Example 4: Accessing and Slicing
arr = array.array('i', [5, 10, 15, 20, 25])

print("Access index 1:", arr[1])      # 10
print("Last element:", arr[-1])       # 25
print("Slice from 1 to 3:", arr[1:4]) # array('i', [10, 15, 20])

print("\n" + "-"*50 + "\n")

# Key Points:
1. Arrays store elements of the same type.
2. Use append(), insert(), remove(), and pop() for modifications.
3. Arrays are memory-efficient for numeric data.
