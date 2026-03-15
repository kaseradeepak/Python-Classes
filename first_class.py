# print("Hey Everyone!")

# print("Hi")

# print(10)

# print(10 + 20)

# print("10" + " 20") 

# print("Hi" + "Everyone")

# Some random comment
# Variables - Containers where we can store data.
# name - string
# age - int/float
# RollNumber - int
# is_passed - True/False - Boolean

# Python is a Dynamically typed language.
# name = "Chirag"
# print(type(name))

# marks = 99
# print(type(marks))

# percentage = 93.67
# print(type(percentage))

# is_passed = True
# print(type(is_passed))

# Integer, Float, String, Boolean, NoneType

# a = None
# print(type(a))

# String with multiple lines.
# \n -> Escape Character for new line.
# """ -> For multi line strings
# para = "lkjfklsdjfkljskldfjldsg \n fgldfl;gl;dfkg;ldf"


# para = """kskldfjksdjfklsdjflksd
# sdjfklsdjflksdjgf
# lkdsjkldjglkdfjgl
# ;jdfklgjdkflgjklfd
# slkfjdfklgjkldfjgklfdjglkfdg
# """

# sample = 'hey everyone, I am \'Deepak\' '

# print(para)

# x = 10.5
# X = 19

# print(x)
# print(X)

# student_marks = 90 # Snake Case
# studentMarks = 90 # Camel Case
# StudentMarks = 90 # Title Case

# a = 10
# print(type(a))

# a = "Masai"
# print(type(a))

# Type Casting: Converting a variable from one type to another type.
# Implicit Type Casting, Explicit Type Casting
# a = 10
# print(type(a))

# Convert int to string.
# a = str(a)
# print(type(a))

# x = 10 # int 
# y = 18.67 # float

# print(int(y))

# c = x+y 
# print(c, type(c))

# s = "masai"
# print(type(s))

# s = int(s)
# print(type(s))

# x = "17.89.86"
# y = float(x)
# print(y, type(y))

# String to boolean
# Empty string -> False
# Everything else -> True
# a = "True"
# b = bool(a)
# print(b, type(b))

# Integer to Bool
# 0 -> false
# Everything else -> True
# a = -11
# b = bool(a)
# print(b, type(b))

# Float to String
# x = 3.14
# y = str(x)
# print(y, type(y))

# x = input('Enter first value: ')
# # print(type(x))

# y = input('Enter second value:')
# # print(type(y))

# print(int(x) + int(y))

# a = "12 34"
# b = int(a)
# print(b, type(b))

# +, -, * 
# print("masai" * 10)


# True - 1, False - 0
# print(5 + False)

# print(1234 + None)

# print(19.89 - True)

# print(10.7534 / 2.4789)
# print("masai" / 10)

# % Modulo Operator - remainder
# print(type(10%2)) 

# print(type(3.14 % 2))

# // -> Floor Division Operator
# print(20 // 7)

# Floor of a number => Greatest integer which is less than or equal to the given number.
# ceil of a number => Smallest integer which is greater than or equal to the given number
# import math
# print(math.ceil(3.14))
# print(math.ceil(10.000000000001))

#Power -> **
# print(2 ** 10) # 2 power 10
# print(3 ** 2)

# Comparison
# < <= > >= == 
# != Not equal 

# print(10 == 10)
# print(10 == 10.0)
# print(10 == 10.0001)
# print(10 == None)
# print(10 == '10.0')

# ASCII value
# print(None == "")

# print('a' > 'b')

# print('Masai' > 'Masx')

#ASCII values : a-z : 97-122, A-Z : 65-90
# print('a' < 'A')

# prime number
# DRY - Don't Repeat Yourself

def is_prime(x):
    # Check if the number is prime or not.
    print("is_prime function")


x = int(input())
if(x > 100):
    print("Number is greater than 100")
elif x == 100:
    print("Number is equal to 100")
else:
    print("Number is less than 100")