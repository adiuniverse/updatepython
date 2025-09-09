# 1.Program to find the largest number between two numbers
def largest(num1 , num2):

    if num1 > num2:
        print("num1 is larger")
    else:
        print("num2 is larger")

    
largest(100 , 20)


# 2.Program to find the largest number between three numbers
def largestNum(num1 , num2 , num3):
    
    if num1 > num2:
        print("num1 is larger")
    elif num2 > num3:
        print("num2 is larger")
    else:
        print("num3 is larger")
    

largestNum(10, 20 , 30)



# 3.Program to find the sum of two numbers
def sum(num1 , num2):

    sum = num1 + num2
    print(sum)
sum(10 , 20)



# 4.Program to find the sum and average of three numbers
def sumNumbers(num1 , num2, num3):

    sum = num1 + num2 + num3
    print("sum is :" , sum)
    average = sum / 3
    print("average is :" , average)

sumNumbers(10, 20 , 30)



# 5.Program to print the food menu
def menu(num):

    if num == 1:
        print("you ordered sadhya")
    elif num == 2:
        print("you ordered biriyani")
    elif num == 3:
        print("you ordered vegbiriyani")
    else:
        print("you ordered nothing")
    
menu(1)



# 6.Program to print the mathematical operations
def maths(options):

    if options == "+":
        print("positive")
    elif options == "-":
        print("negative")
    elif options == "*":
        print("multiply")
    elif options == "/":
        print("divide")
    else:
        print("Invalid Choice")
    
maths("+")




# 7.Program to print 1 to 10 by using for loop
def numbers(num):

    for i in range(1, num + 1):
        print(i)

numbers(10)



# 8.Program to print 10 to 1 by using for loop
def number(num):

    for i in range(num, 0 ,-1):
        print(i)

    
number(10)




# 9.Program to print Hello 10 times
def hello(num):

    for i in range(1, num + 1):
           print("Hello")
hello(10)





# 10.Program to print 1 to 10 by using while loop
def Numbers(num):

    i = 1
    while i<=num:
        print(i)
        i = i+ 1
    
Numbers(10)




# 11.Program to print 10 to 1 by using while loop
def Number(num):

    i = num
    while i>=1:
        print(i)
        i = i - 1

Number(10)



# 12.Program to find the swapping of two numbers
def swapping():

    a = 10
    b = 20
    temp = a
    a = b
    b = temp
    print("a is :" , a)
    print("b is :" , b)

swapping()




# 13.Program to find the given number is odd or even
def oddeven(num):

    if num % 2 == 0:
        print("even")
    else:
        print("odd")
    
oddeven(10)



# 14.Program to find the sum of numbers upto a lmit
def sumofNumbers(num):

    sum = 0
    for i in range(1, num + 1):
        sum = sum + i
    print(sum)

sumofNumbers(10)




# 15.Program to find the even numbers upto a limit
def evenNumber(num):

    for i in range(1, num + 1):
        if i % 2 == 0:
            print(i)

evenNumber(10)


# 16.Program to find the number is found or not found in an array
def founds(num):

    array = [10, 20 , 30 , 40 , 50]
    found = False
    for i in range(0, len(array)):
        if num == array[i]:
            found = True
    if found == True:
         print("yes number found")
    else:
        print("no number found")

founds(10)




# 17.Program to count how many times the number is founds in an array
def counts(num):

    array = [10, 20 , 30 , 10 , 10]
    count = 0
    for i in range(0,len(array)):
        if num == array[i]:
            count = count + 1
    print("count is :" , count)

counts(10)




# 18.Program to find the sum of all values in the given array
def arraySum():

    array = [10 , 20 , 30 , 40 , 50]
    sum = 0
    for i in range(0,len(array)):
        sum = sum + array[i]
    print("sum is :" , sum)

arraySum()



# 19.Program to find the value is placed in which position in an array
def Position(num):

    array = [10, 20 , 30 , 40 , 50]
    for i in range(0, len(array)):
        if num == array[i]:
            break
    print("Position is :"  , (i + 1))
    
Position(10)




# 20.Program to find the largest number in an array
def arrayLargest():

    array = [10,20,120,100,90]
    largest = 0
    for i in range(0, len(array)):
        if array[i] > largest:
            largest = array[i]
    print("largest is :" , largest)

arrayLargest()




# 21.Program to find the secondlargest number in an array
def secondLargest():

    array = [10, 20, 120, 100, 80, 90]
    largest = 0
    secondlargest = 0
    for i in range(0, len(array)):
        if array[i] > largest:
            largest = array[i]
    
    for i in range(0,len(array)):
        if largest == array[i]:
            continue
        else:
             if array[i] > secondlargest:
                secondlargest = array[i]
    print("secondlargest is :" , secondlargest)

secondLargest()





# 22.Program to find the sum of digits of the given number
def sumDigits(num):

    sum = 0
    while num !=0:
        rem = (num % 10)
        sum = sum + rem
        num = (num / 10)

    print("sum is :" , sum)

sumDigits(123)





# 23.Program to check the given number is paliendrome or not
def Paliendrome(num):

    Num = num
    result = 0
    while num!=0:
        rem = (num % 10)
        result = (result * 10) + rem
        num = (num // 10)
    if Num == result:
        print("Yes paliendrome")
    else:
        print("No paliendrome")

Paliendrome(121)




# 24.Program to find the given number is armstrong or not
def armstrong(num):
    
    Num = num
    result = 0
    while num!=0:
        rem = (num % 10)
        result = result + (rem * rem * rem)
        num = (num // 10)
    if Num == result:
        print("Yes armstrong")
    else:
        print("No armstrong")


armstrong(153)






# 25.Program to find the given number is prime or not
def Prime(num):

    if num<=1:
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    return True
    
result = Prime(11)
print(result)




# 26.Program to find the fibonocci series upto a limit
def Fibonocci(num):

    a = 0
    b = 1
    print(a)
    print(b)
    for i in range(0, num + 1):
        temp = a + b
        print(temp)
        a = b
        b = temp

Fibonocci(5)




# 27.Program to find the factors of the given number
def factors(num):

    for i in range(1,num +1):
       if  num % i == 0:
           print(i)

    
factors(12)




# 28.Program to find the factorial of the given number

def factorial(num):

    fact = 1
    if num == 0:
        print("factorial of the number is 1")
    elif num <0:
        print("factorial of the negative number is not possible")
    else:
        for i in range(1, num + 1):
           fact = fact * i

        print("factorial of the number is :" , fact)

factorial(4)




# 29.Program to print right triangle star pattern
# *
# * *
# * * *
# * * * *
# * * * * *

def rightTriangle(num):

    for i in range(1, num + 1):
        for j in range(1,i+1):
            print("*" , end = "")

        print()

rightTriangle(5)




# 30.Program to print inverted right triangle star pattern
# * * * * *
# * * * *
# * * *
# * *
# *

def invertedTriangle(num):

    for i in range(num , 0, -1):
        for j in range(1, i+1):
            print("*" , end ="" )
        print()

invertedTriangle(5)






# 31.Program to print mirrored right triangle star pattern
#                *
#             *  *
#          *  *  *
#       *  *  *  *
#   *   *  *  *  *




def mirroredRight(num):

    for i in range(1,num+1):
        for k in range(1,(num-i)+1):
            print(" " , end = "")
        for j in range(1,i+1):
            print("*" , end = "")
        print()

mirroredRight(5)




# 32.Program to print inverted mirrored right triangle star pattern

# * * * * *  
#   * * * *
#     * * *
#       * *
#         *



def invertedMirrored(num):

    for i in range(num , 0, -1):
        for k in range(1, (num - i)+1):
            print(" " , end = "")
        for j in range(1, i+1):
            print("*" , end = "")
        print()

invertedMirrored(5)





# 33.Program to print pyramid star pattern
    #                *
    #             *  *  *
    #         *   *  *  *  *
    #      *  *   *  *  *  *  *
    #   *  *  *   *  *  *  *  *  *


def pyramidStar(num):

    for i in range(1,num+1):
        for k in range(1, (num - i)+1):
            print(" " , end = "")
        for j in range(1,i+1):
            print("*" , end = "")
        for l in range(2,i+1):
            print("*" , end = "")


        print()


pyramidStar(5)




# 34.Program to print inverted pyramid star pattern

#   * * * * *
#     * * *
#       *



def invertedPyramid(num):

   for i in range(num,0,-1):
        for k in range(1,(num-i)+1):
            print(" " , end = "")
        for j in range(1, i+1):
            print("*" , end = "")
        for l in range(2,i+1 ):
            print("*" , end = "")

        print()

invertedPyramid(5)




# 35.Program to print square star pattern

# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *


def squareStar(num):

    for i in range(1,num+1):
        for j in range(1,num +1):
            print("*" , end = " ")
        print()

squareStar(5)


# 36.Program to print the pattern
# 1
# 2 2
# 3 3 3 
# 4 4 4 4
# 5 5 5 5 5


def pattern(num):

    for i in range(1,num +1):
        for j in range(1,i+1):
            print(i , end = " ")
        print()

pattern(5)



# 37.Program to print the pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5


def patterns(num):

    for i in range(1,num+1):
        for j in range(1,i+1):
            print(j , end = " ")
        print()

patterns(5)




# 38.Program to print the pattern
# 1
# 1 1
# 1 1 1
# 1 1 1 1
# 1 1 1 1 1


def patternOne(num):

    for i in range(1,num+1):
        for j in range(1,i+1):
            print("1" , end = " ")
        print()

patternOne(5)