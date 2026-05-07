# First Question: "Even or Odd"
# Create a function that takes an inteer as an artument...
# Returns "Even" for even numbers or "Odd" for odd numbers

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else: 
        return "Odd"

print(even_or_odd(2))
print(even_or_odd(5))
print(even_or_odd(6))
print(even_or_odd(1))


# Second Question: "Convert a Number to a String!"
# Creat a function...
# Transforms a number (integer) into a string

def number_to_string(num):
    return str(num)

print(number_to_string(5-2))
print(number_to_string(45+4))
print(number_to_string(938))


# Third Question: "Remove String Spaces"
# Create a function...
# Removes spaces from the string, then...
# Returns the resultanta string

def no_space(x):
    return x.replace(" ", "")

print(no_space("8 j 8   mBliB8g  imjB8B8  jl  B"  "8j8mBliB8gimjB8B8jlB"
"8 8 Bi fk8h B 8 BB8B B B  B888 c hl8 BhB fd"  "88Bifk8hB8BB8BBBB888chl8BhBfd"
"8aaaaa dddd r     "  "8aaaaaddddr"))


# Fourth Question: "Vowel Count"
# Return the number (count) of vowels in the string...
# The input string will only consist of lower-case letters and/or spaces
# a, e, i, o, u are vowels, but not y

def get_count(x):
    vowels = "aeiouAEIOU"
    count = 0
    for char in x: 
        if char in vowels:
            count += 1
    return count

print(get_count("This is a sentence."))
print(get_count("It could be any sentence."))
print(get_count("But it is this sentence."))