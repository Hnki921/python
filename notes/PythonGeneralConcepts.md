# 🐍 Python Programming Concepts Checklist

## ✅ General Programming Concepts

### 🔤 Basics

- [ ] 🟢 Variables
- [ ] 🔢 Data types (int, float, str, bool)
- [ ] ➕ Operators (`+`, `-`, `*`, `/`, `%`, `//`, `**`)
- [ ] 📥 Input (`input()`)
- [ ] 📤 Output (`print()`)

### 🔁 Control Flow

- [ ] 🔀 `if`, `elif`, `else` statements
- [ ] 🔁 `for` loops
- [ ] 🔄 `while` loops
- [ ] 🛑 `break`, `continue`, `pass`

### 🧰 Functions

- [ ] 🏗️ Define functions with `def`
- [ ] 🎯 Parameters & Arguments
- [ ] 🔙 Return values
- [ ] 🧭 Scope: Local vs Global

### 📦 Data Structures

- [ ] 📃 Lists
- [ ] 📎 Tuples
- [ ] 🔁 Sets
- [ ] 🧾 Dictionaries
- [ ] 🧵 Strings (sequence operations)

---

## 🐍 Python-Specific Concepts

### 🐛 Error Handling

- [ ] ⚠️ `try`, `except`
- [ ] ✅ `else`, `finally`
- [ ] 🚫 `raise` custom exceptions

```python
# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Multiple exceptions
try:
    num = int(input("Enter a number: "))
    result = 10 / num
except (ValueError, ZeroDivisionError) as e:
    print(f"Error: {e}")

# try-except-else-finally
try:
    file = open("data.txt", "r")
except FileNotFoundError:
    print("File not found!")
else:
    content = file.read()
    print("File read successfully")
finally:
    if 'file' in locals():
        file.close()
    print("Cleanup complete")

# Custom exceptions
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

def validate_age(age):
    if age < 0:
        raise CustomError("Age cannot be negative")
    return age
```

### 📦 Modules & Packages

- [ ] 📥 `import`, `from`, `as`
- [ ] 🧰 Use built-in modules (e.g., `math`, `random`)
- [ ] ✍️ Create your own module

### 🧱 Object-Oriented Programming (OOP)

- [ ] 🏗️ `class`, `object`
- [ ] 🚪 `__init__` constructor
- [ ] 🙋 `self` keyword
- [ ] 🔁 Inheritance
- [ ] 🧬 Polymorphism
- [ ] 🔒 Encapsulation
- [ ] ✨ Magic/Dunder methods (`__str__`, `__len__`, etc.)

```python
# Basic class definition
class Person:
    # Class variable
    species = "Homo sapiens"
    
    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age
        self._private_var = "I'm private"  # Convention for private
    
    def greet(self):
        return f"Hello, I'm {self.name}"
    
    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"
    
    def __len__(self):
        return len(self.name)

# Inheritance
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call parent constructor
        self.student_id = student_id
    
    def greet(self):  # Method overriding (Polymorphism)
        return f"Hi, I'm {self.name}, student ID: {self.student_id}"
    
    def study(self):
        return f"{self.name} is studying"

# Usage
person = Person("Alice", 30)
print(person.greet())  # Hello, I'm Alice
print(str(person))     # Person(name=Alice, age=30)
print(len(person))     # 5

student = Student("Bob", 20, "S123")
print(student.greet()) # Hi, I'm Bob, student ID: S123
print(student.study()) # Bob is studying

# Polymorphism in action
people = [Person("Charlie", 25), Student("Diana", 22, "S456")]
for person in people:
    print(person.greet())  # Each calls their own version
```

### 📜 File Handling

- [ ] 📄 Read/write files with `open()`
- [ ] 🔁 File modes: `r`, `w`, `a`, `rb`, etc.
- [ ] ✅ Use `with` context manager

### 🌀 Iterators & Generators

- [ ] ⏭️ `iter()`, `next()`
- [ ] 🪄 Generator functions with `yield`
- [ ] ⚡ Generator expressions

```python
# Custom Iterator
class CountDown:
    def __init__(self, start):
        self.start = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.start <= 0:
            raise StopIteration
        self.start -= 1
        return self.start + 1

# Using the iterator
countdown = CountDown(3)
for num in countdown:
    print(num)  # 3, 2, 1

# Generator function with yield
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Using generator
fib_gen = fibonacci(5)
print(list(fib_gen))  # [0, 1, 1, 2, 3]

# Generator with infinite sequence
def infinite_squares():
    num = 0
    while True:
        yield num ** 2
        num += 1

# Using next() with generator
squares = infinite_squares()
print(next(squares))  # 0
print(next(squares))  # 1
print(next(squares))  # 4

# Generator expressions
squares_gen = (x**2 for x in range(5))
print(list(squares_gen))  # [0, 1, 4, 9, 16]

# Memory efficient file reading
def read_large_file(file_path):
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()

# Usage: for line in read_large_file('huge_file.txt'):
```

### 🔗 Comprehensions

- [ ] 📋 List comprehensions
- [ ] 🔁 Set comprehensions
- [ ] 🧾 Dict comprehensions

### ⏳ Context Managers

- [ ] 🧠 `with` keyword usage
- [ ] 🧰 Create custom context managers with `__enter__`, `__exit__`

```python
# Basic file handling with context manager
with open('data.txt', 'w') as file:
    file.write('Hello, World!')
# File is automatically closed

# Custom context manager using class
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter__(self):
        print(f"Connecting to {self.db_name}")
        self.connection = f"Connection to {self.db_name}"
        return self.connection
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing connection to {self.db_name}")
        if exc_type:
            print(f"Exception occurred: {exc_val}")
        return False  # Don't suppress exceptions

# Using custom context manager
with DatabaseConnection("mydb") as conn:
    print(f"Working with {conn}")
    # Connection automatically closed

# Context manager using contextlib
from contextlib import contextmanager

@contextmanager
def timer():
    import time
    start = time.time()
    print("Timer started")
    try:
        yield
    finally:
        end = time.time()
        print(f"Timer ended. Elapsed: {end - start:.2f}s")

# Using contextlib decorator
with timer():
    import time
    time.sleep(1)
    print("Doing some work...")

# Multiple context managers
with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
    content = infile.read()
    outfile.write(content.upper())
```

### 🔧 Lambda & Functional Tools

- [ ] 🪝 Lambda (anonymous) functions
- [ ] 🗺️ `map()`, 🧹 `filter()`, 📉 `reduce()`

### 🎛️ Decorators

- [ ] 🧩 Basic decorators with `@`
- [ ] 🔁 Use `functools.wraps`
- [ ] 🎭 Class decorators

### 🔁 Recursion

- [ ] 🔄 Define recursive functions
- [ ] ⚓ Base and recursive cases

```python
# Basic recursion - Factorial
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    # Recursive case
    else:
        return n * factorial(n - 1)

print(factorial(5))  # 120

# Fibonacci sequence
def fibonacci(n):
    # Base cases
    if n <= 1:
        return n
    # Recursive case
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(8)])  # [0, 1, 1, 2, 3, 5, 8, 13]

# Binary search (recursive)
def binary_search(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    # Base case: element not found
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    # Base case: element found
    if arr[mid] == target:
        return mid
    # Recursive cases
    elif arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, right)

sorted_list = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(sorted_list, 7))  # 3

# Tree traversal (recursive)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder_traversal(root):
    if root is None:
        return []
    
    result = []
    result.extend(inorder_traversal(root.left))   # Left
    result.append(root.val)                       # Root
    result.extend(inorder_traversal(root.right))  # Right
    return result

# Create a simple tree: 2
#                      / \
#                     1   3
root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)
print(inorder_traversal(root))  # [1, 2, 3]
```

### 🧵 Multithreading & Multiprocessing

- [ ] 🧵 `threading` module
- [ ] 💻 `multiprocessing` module
- [ ] ⚠️ Understand GIL (Global Interpreter Lock)

### 🧪 Debugging & Testing

- [ ] 🧷 `assert` statements
- [ ] ✅ `unittest` module
- [ ] 🐞 `pdb` debugger

### 🔍 Introspection & Reflection

- [ ] 🔍 `type()`, `dir()`, `id()`
- [ ] 📦 `getattr()`, `setattr()`, `hasattr()`
- [ ] 🧩 `isinstance()`, `callable()`

### ✍️ Type Hints (Python 3.5+)

- [ ] 📝 Basic hints (`def add(a: int) -> int`)
- [ ] 🔡 Use `typing` module (`List`, `Dict`, `Optional`, etc.)

### 🧩 Collections & Advanced Data Structures

- [ ] 📊 `Counter`, `defaultdict`, `deque` (from `collections`)
- [ ] 🪜 `heapq`, `bisect`

### 🌐 Virtual Environments & Pip

- [ ] 📁 Create virtual env (`python -m venv`)
- [ ] 📦 Install packages with `pip`
- [ ] 🧾 Manage `requirements.txt`

---

## 📚 Popular Libraries to Explore

> *(Optional but important for real-world projects)*

- [ ] 🔢 NumPy
- [ ] 📊 Pandas
- [ ] 📈 Matplotlib / Seaborn
- [ ] 🌐 Requests
- [ ] 🧹 BeautifulSoup / Scrapy
- [ ] 🌍 Flask / Django
- [ ] 🖼️ Tkinter
- [ ] 🎮 Pygame

---

📝 **Tip**: Use `[x]` to check off completed topics and track your progress.

