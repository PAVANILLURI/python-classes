print("python deta types")
'''1. What are Data Types in Python?
A data type specifies what kind of value a variable stores.

For example:
- 10 is an integer.
- 10.5 is a float.
- "Python" is a string.
- True is a Boolean.
Python automatically identifies the data type when we assign a value to a variable.'''
# examples for diffrent deta types
a = 10
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))

'''2. Main Categories of Python Data Types
Python has the following built-in data type categories:
Python Data Types
1. Numeric Types

int, float, complex

2. Boolean Type

bool

3. Sequence Types

str, list, tuple, range

4. Mapping Type

dict

5. Set Types

set, frozenset

6. Binary Types

bytes, bytearray, memoryview

7. None Type

NoneType
'''
'''. Numeric Data Types
Numeric data types are used to store numbers. Python has three main numeric types.
A. Integer (int)
An integer is a whole number without a decimal point.

Examples: 10, 20, -5, 100.'''
# examples for  int deta type
a = 100
b = -20

print(a)
print(b)
print(type(a))

# flot deta type

'''B. Float (float)
A float is a number that contains a decimal point.

Examples: 10.5, 25.75, -5.5.'''
#example for float deta type
a = 10.5
b = 25.75

print(a)
print(b)
print(type(a))

'''C. Complex (complex)
A complex number contains a real part and an imaginary part.

It is written in the form a + bj, where j represents the imaginary unit.'''
# example for complex  deta type 
a = 5 + 3j
b = 2 + 4j

print(a)
print(type(a))
print(a + b)

'''4. Boolean Data Type (bool)
Boolean data types represent only two values:
- True
- False
They are mainly used in conditions and decision-making.'''
# examples for boolen deta type
a = 10
b = 5

print(a > b)
print(a < b)
print(type(a > b))

'''5. Sequence Data Types
Sequence data types store multiple values in an ordered manner.

Python has four important sequence types.
A. String (str)
A string is a collection of characters enclosed in single quotes, double quotes, or triple quotes.

Examples: "Python", 'Hello'.'''
# example for string deta type
name = "Python"

print(name)
print(name[0])
print(name[1])
print(type(name))

'''B. List (list)
A list is a collection of multiple values enclosed in square brackets [].'''
#example for list   
fruits = ["Apple", "Banana", "Mango"]

print(fruits)
print(fruits[0])

fruits.append("Orange")

print(fruits)
print(type(fruits))

'''mportant points:
- Lists are ordered.
- Lists are mutable (can be changed).
- Duplicate values are allowed.
- Different data types can be stored together.'''

'''C. Tuple (tuple)
A tuple is a collection of values enclosed in parentheses ().'''
#example for tuple
numbers = (10, 20, 30, 40)

print(numbers)
print(numbers[0])
print(type(numbers))
'''Important points:
- Tuples are ordered.
- Tuples are immutable.
- Duplicate values are allowed.'''

'''D. Range (range)
The range data type generates a sequence of integers, commonly used in loops.'''
#example for range detetype
numbers = range(1, 6)

for i in numbers:
    print(i)

'''6. Mapping Data Type – Dictionary (dict)
A dictionary stores data in key-value pairs.

It is enclosed in curly brackets {}.'''
# example for dictonary
student = {
    "name": "Ravi",
    "age": 20,
    "marks": 90
}

print(student)
print(student["name"])
print(student["age"])
print(type(student))
'''Important points:
- Stores key-value pairs.
- Keys must be unique.
- Dictionaries are mutable.
- Values can be of different data types.'''

'''7. Set Data Types
Python has two set types.
A. Set (set)
A set is an unordered collection of unique values.

It is created using curly brackets {} or set().'''
# example for set deta type
numbers = {10, 20, 30, 10, 20}

print(numbers)
print(type(numbers))
'''Important points:
- Duplicate values are removed.
- Sets are mutable.
- Sets do not support indexing.'''

'''8. Binary Data Types
Binary data types are used to store and work with binary data (bytes).

Python has three binary data types.
A. Bytes (bytes)
Bytes are an immutable sequence of values from 0 to 255.'''

'''9. None Data Type (NoneType)
None represents the absence of a value.

It is used when a variable has no value or a function does not return a meaningful result.'''
# example of total deta types  program
a = 10
b = 10.5
c = 5 + 3j
d = True
e = "Python"
f = [10, 20, 30]
g = (10, 20, 30)
h = {10, 20, 30}
i = {"name": "Ravi", "age": 20}
j = range(1, 5)
k = None

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))

'''13. Quick Revision Table
Data type	Example	Description
int	10	Whole number
float	10.5	Decimal number
complex	2+3j	Complex number
bool	True	True or False
str	"Hello"	Text
list	[1,2,3]	Changeable collection
tuple	(1,2,3)	Unchangeable collection
range	range(5)	Integer sequence
dict	{"a":1}	Key-value pairs
set	{1,2,3}	Unique elements
frozenset	frozenset({1,2})	Immutable set
bytes	b"ABC"	Immutable binary data
bytearray	bytearray(3)	Mutable binary data
memoryview	memoryview(b"ABC")	Binary memory access
NoneType	None	No value
'''

