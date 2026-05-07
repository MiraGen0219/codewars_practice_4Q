# Codewars Python Solutions

A collection of beginner-friendly Python coding challenge solutions completed from [Codewars](https://www.codewars.com/).  
These exercises focus on strengthening core Python fundamentals such as conditionals, string manipulation, loops, functions, and basic algorithms.

---

## Table of Contents

- [Overview](#overview)
- [Challenges Included](#challenges-included)
- [Concepts Practiced](#concepts-practiced)
- [Technologies Used](#technologies-used)
- [How to Run](#how-to-run)
- [Example Output](#example-output)
- [Future Improvements](#future-improvements)

---

# Overview

This project contains Python solutions to several beginner-level coding exercises from Codewars.  
Each challenge is solved using simple, readable Python code and includes example function calls using `print()` statements for testing.

The goal of this project is to practice:

- Writing reusable functions
- Working with strings and numbers
- Using loops and conditionals
- Improving logical thinking and problem-solving skills
- Becoming more comfortable with Python syntax

---

# Challenges Included

## 1. Even or Odd

Creates a function that determines whether a number is even or odd.

### Skills Used
- Modulus operator `%`
- Conditional statements
- Return values

```python
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
```

---

## 2. Convert a Number to a String

Transforms an integer into a string using Python's built-in `str()` function.

### Skills Used
- Type conversion
- Function returns

```python
def number_to_string(num):
    return str(num)
```

---

## 3. Remove String Spaces

Removes all spaces from a string using `.replace()`.

### Skills Used
- String methods
- String manipulation

```python
def no_space(x):
    return x.replace(" ", "")
```

---

## 4. Vowel Count

Counts the number of vowels in a string.

### Skills Used
- Loops
- Conditionals
- Character comparison
- Counters

```python
def get_count(x):
    vowels = "aeiouAEIOU"
    count = 0

    for char in x:
        if char in vowels:
            count += 1

    return count
```

---

# Concepts Practiced

This project demonstrates practice with:

- Python functions
- Parameters and arguments
- Conditional logic
- Loops
- String methods
- Integer operations
- Counting algorithms
- Clean code formatting

---

# Technologies Used

- Python 3
- Visual Studio Code
- Codewars

---

# How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/your-repository-name.git
```

2. Navigate into the project folder:

```bash
cd your-repository-name
```

3. Run the Python file:

```bash
python codewars_solutions.py
```

---

# Example Output

```python
Even
Odd
Even
Odd

3
49
938

8j8mBliB8gimjB8B8jlB

6
8
7
```

---

# Future Improvements

Possible future additions:

- More Codewars challenge solutions
- Intermediate-level algorithm problems
- Improved input validation
- Unit testing with `pytest`
- Better file organization by challenge difficulty
- Adding comments and explanations for each solution
