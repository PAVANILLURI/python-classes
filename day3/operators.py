# arthametic operators
# +, - ,* ,/,//,%,
# arthamatic operators
a = 20
b = 5
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Power:", a ** b)


'''2. Comparison (Relational) Operators
Comparison operators compare two values. They always return either True or False.
Operator	Meaning	Example	Result
==	Equal to	10 == 10	True
!=	Not equal	10 != 5	True
>	Greater than	10 > 5	True
<	Less than	5 < 10	True
>=	Greater than or equal	10 >= 10	True'''
#example
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")


'''3. Assignment Operators
Assignment operators assign values to variables and update existing values.
Operator	Example	Meaning
=	a = 10	Assign value
+=	a += 5	Add and assign
-=	a -= 5	Subtract and assign
*=	a *= 5	Multiply and assign
/=	a /= 5	Divide and assign
%=	a %= 5	Modulus and assign
//=	a //= 5	Floor divide and assign
**=	a **= 2	Power and assign
&=	a &= 5	Bitwise AND and assign
\|=	a |= 5	Bitwise OR and assign
^=	a ^= 5	Bitwise XOR and assign
>>=	a >>= 1	Right shift and assign'''


# logical operator
'''| Operator | Meaning |
|---|---|
| `and` | Both conditions must be True |
| `or` | At least one condition must be True |
| `not` | Reverses the condition |
'''
# example for and
a = 10
b = 20
print(a > 5 and b > 10)
#example for or
a = 10
b = 20

print(a > 15 or b > 10)
#example for not
a = 10

print(not(a > 5))

'''5. Bitwise Operators
Bitwise operators perform operations on binary numbers (0s and 1s).
Operator	Name	Meaning
&	AND	Both bits are 1
\|	OR	At least one bit is 1
^	XOR	Bits are different
~	NOT	Inverts the bits
<<	Left shift	Shifts bits left
>>	Right shift	Shifts bits right'''
#example for bitwise operators
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)

'''6. Membership Operators
Membership operators check whether a value is present in a sequence such as a list, tuple, string, or set.

There are two operators:
- in – Checks whether an element exists.
- not in – Checks whether an element does not exist.'''
#example for in operator
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
# example for not in operator
fruits = ["apple", "banana", "mango"]

print("grapes" not in fruits)

'''7. Identity Operators
Identity operators check whether two variables refer to the same object, not just whether their values are equal.

Two operators:
- is – Same object.
- is not – Different objects.'''
#example for is 
a = [10, 20, 30]
b = a

print(a is b)
#example for is not
a = [10, 20, 30]
b = [10, 20, 30]

print(a is not b)