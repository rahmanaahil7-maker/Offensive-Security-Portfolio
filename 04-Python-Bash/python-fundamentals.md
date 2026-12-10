
# Python Fundamentals

## 1. Introduction

Python is a high-level programming language widely used in cybersecurity, automation, scripting and network programming.

## 2. Variables

```python
name = "Security Researcher"
age = 20
is_learning = True

print(name)
print(age)
print(is_learning)
```

## 3. Data Types

- int
- float
- str
- bool
- list
- tuple
- set
- dict

## 4. Conditional Statements

```python
port = 443

if port == 443:
    print("HTTPS Port")
else:
    print("Different Port")
```

## 5. Loops

For loop:

```python
for port in [22, 80, 443]:
    print(port)
```

While loop:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

## 6. Functions

```python
def greet(name):
    return f"Hello, {name}"

print(greet("Security Researcher"))
```

## 7. Lists and Dictionaries

```python
ports = [22, 80, 443]

services = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS"
}

print(ports)
print(services)
```

## 8. File Handling

```python
with open("notes.txt", "w") as file:
    file.write("Python for Cybersecurity")
```

Read a file:

```python
with open("notes.txt", "r") as file:
    print(file.read())
```

## 9. Exception Handling

```python
try:
    number = int(input("Enter a number: "))
    print(number)
except ValueError:
    print("Invalid number")
```

## 10. Modules

```python
import os
import socket
import platform
```

## 11. Cybersecurity Applications

- Automation scripts.
- Log analysis.
- File processing.
- Network utilities.
- Security testing tools.

## 12. Key Learnings

- Python syntax.
- Data structures.
- Conditions and loops.
- Functions.
- File handling.
- Exception handling.
- Modules and libraries.
