# Python Functions
# 1.To print message hello world
def message():
    print("Hello World")
message()



# 2.To print hello ramu
def message(name):
    print("hello" + name)
message("Ramu")



# 3.To find sum of two numbers
def sum(num1, num2):
    sum = num1 + num2
    print(sum)
sum(5,6)



# 1.Function without argument and without return values

def sum():
    num1 = int(input("enter your first number"))
    num2 = int(input("enter your second number"))
    sum = num1 + num2
    print(sum)
sum()



# 2.Function with arguments without return values
num1 = int(input("enter your first number"))
num2 = int(input("enter your second number"))
def sum(num1, num2):
    
    sum = num1 + num2
    print(sum)

sum(num1 , num2)



# 3.Function with return values without arguments
def sum():
    num1 = int(input("enter your first number"))
    num2 = int(input("enter your second number"))
    sum = num1 + num2
    return sum
result = sum()
print(result)



# 4.Function with arguments and with return values
num1 = int(input("enter your first number"))
num2 = int(input("enter your second number"))
def sum(num1, num2):
    sum = num1 + num2
    return sum
result = sum(num1,num2)
print(result)