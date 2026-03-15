# Print numbers from 1 to 1000.
# print(1)
# print(2)
# print(3)
# print(4)
# .....
# print(1000)
# DRY - Don't Repeat Yourself.

# count = 1
# while count <= 100:
#     print(count)
#     count += 1

# Print numbers from 100 to 1
# count = 100
# while count >= 1:
#     print(count)
#     count -= 1

# Break & Continue Statements.

# Break - It terminates the loop
# count = 1
# while count <= 100:
#     if count == 50:
#         break  # Break the loop here, and don't execute the next iterations.

#     print(count, end = " ")
#     count += 1

# Continue - It skips the current iteration and then continue.

# count = 0
# while count < 100:
#     count += 1
    
#     if count == 50:
#         continue  # Skip the current iteration

# #     print(count, end = " ")

# # While-Else loop in Python.
# # Else block only executes if the loop successfully terminates without the break statement.

# count = 1
# while count <= 100:
#     if count == 150:
#         break

#     print(count, end = " ")
#     count += 1
# else:
#     print("While-Else Loop")

# Range Function in Python.

# n = int(input("Enter a number: "))
# range(start, end, jump)
# range(n) # range of the number from 0 to n-1
# range(10) == range(0, 10) => 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
# range(10, 14) => 10, 11, 12, 13
# range(-5, -1) => -5, -4, -3, -2
# range(10, 1) => Nothing


# range(start, end, jump)
# range(10, 20, 2) => 10, 12, 14, 16, 18
# range(0, -5, 2) => nothing 
# range(0, -5, -1) => nothing
# range(-5, 0, 1) => -5, -4, -3, -2, -1
# range(-5, 0, -1) => Infinite loop.

# for i in range(-5, 0, -1):
#     print(i, end = " ")

# for i in range(10, 0, -1):
#     print(i, end = " ")

# Can we use Break and Continue in the for loop as well ? YES

# pass statement. 
# Just pass, do nothing.
# pass statement just signifies that we will take care of this condition later, as of now we are
# not sure, what to do.

# While-Else
# For-Else: Else block only executes if the loop successfully terminates without the break statement.

# Nested Loops.

# *
# * *
# * * *
# * * * *
# * * * * *

# n = 5
# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end = " ")
#     print()

# n=5
# for i in range(1, n+1):
#     print("* " * i)


# HW: Print star pattern in reverse direction.
#          *
#        * *
#      * * * 
#    * * * *
#  * * * * *

# Functions
def print_hello():
    print("Hello")

def func():
    return "Hello"
    # print("Hi")
    
# print_hello()
# func()

#Note: If a function doesn't have a return statement, it returns None By Default.

def fun(a, b, c) -> str:
    print(a, b, c, sep=" ")
    return 19.56

# out = fun("hey", "everyone", 10)
# print(out)
# print(type(out))


#In Python, list can be hetrogeneous.
# list = [10, 20, 40, "Masai", 10.96, True]
# print(list)

# a = list(range(10))
# print(a)
# list = [10, 20, 40, "Masai", 10.96, True, 20, 20, 'Rinu', 20]
# print(list[10])
# print(list[-3])
# print(list)
# list[4] = "Nisarg"
# print(list)

# for i in range(0, 6):
#     print(list[i])

# print(len(list))

# print(list)

# append(x) => appends x at the end of the list.
# insert(i, x) => inserts value x at index i.

# list.append("Python")

# print(list)

# list.insert(1, 'Java')

# print(list)

#pop(i) => removes and returns the items from the index i, if we don't provide the index, it will return the last value by default.

# pop(12) => IndexError
# list = [10, 20, 40, "Masai", 10.96, True, 20, 20, 'Rinu', 20]
#remove() => removes the first occurent of the value.
# print(list)

# list.remove(20)
# print(list)

# reverse() -> reverses the list.
# list.reverse()
# print(list)

# + Operator on List.
a = [1, 2, 3]
b = [9, 7, 3]

# print(a + b)
# 
# In Operator.

# print(20 in list) # True / False
# print('Aditya' in list)

# s = 'I-love-teaching-more-than-programming.'
# l = s.split('-')
# print(l)

#List Slicing.
# list = [10, 20, 40, "Masai", 10.96, True, 20, 20, 'Rinu', 20]
# # new_list = list[2:6]
# # new_list = list[2:] # extract the elements from index 2 till the end of the list.
# new_list = list[:-1]
# print(new_list)

# list[start:end:jump]

# [[10, 20, 30], ['Masai', 'Rinu', ''], []]

# Python Exception Handling
# Exception: Some error or unexpected situation that has occurred during the program execution.
c = None
try:
    # Inside try block, we write the code which is critical (can throw an exception)
    a = int(input())
    b = int(input())
    c = a / b
    # list = [1, 2, 3]
    # print(list[5])
except ZeroDivisionError:
    # Write the code that will execute when the exception will happen.
    print("Division by ZERO is not allowed, please give some different values.")
except ValueError:
    print("Please provide integer numbers to find the division.")
except Exception as e:
    print(e)
finally: # always executes, irrespective of whether exception happens or not.
    print("Closing DB Connection")

print("Division =", c)
print("Code complete.")

# try - except