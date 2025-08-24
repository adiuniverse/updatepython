# Excepton handling in python

b = 10
try:
    a = 10/b
    print(a)
    print("Try completed")
except ZeroDivisionError:
    print("cannot divided by zero")
print("Program completed")



b = 0
try:
    a = 10/b
    print(a)
    print("Try completed")
except ZeroDivisionError:
    print("cannot divided by zero")
print("Program completed")