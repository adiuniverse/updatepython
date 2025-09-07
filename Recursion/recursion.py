# Python Recursion
# Recursion is the process of calling same function inside that function

# Program to find the sum of numbers upto n limit
def recursion(n):
    if n<=1 :
        return n
    else:
        return n + recursion(n - 1)
result = recursion(10)
print(result)