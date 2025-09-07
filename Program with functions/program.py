# 1.Program to find the largest number between two numbers
# def largest(num1, num2):
    
#     if num1 > num2:
#         print("num1 is larger")
#     else:
#         print("num2 is larger")
# largest(10, 11)



# 2.Program to find the largest number between three numbers
# def larger(num1 , num2 , num3):
#     if num1 > num2:
#         print("num1 is larger")
#     elif num2 > num3:
#         print("num2 is larger")
#     else:
#         print("num3 is larger")
# larger(10, 20 , 30)



# 3.Program to print the sum of two numbers
# def sum(num1 , num2):
#     sum = num1 + num2
#     return sum
# result = sum(10, 20)
# print(result)



# 4.Program to find the sum of three numbers and its average
# def sum(num1 , num2 , num3):
#     sum = num1 + num2 + num3
#     print(sum)
#     average = sum/3
#     print(average)
# sum(10, 20 , 30)




# 5.Program to print the food menu
# def menu(num):
#     if num == 1:
#         print("You ordered sadhya")
#     elif num == 2:
#         print("You ordered biriyani")
#     elif num == 3:
#         print("You ordered vegbiriyani")
#     else:
#         print("You ordered nothing")
# menu(1)



# 6.Program to print the mathematical operations
# def mathematics(option):
#     if option == "+":
#         print("Positive")
#     elif option == "-":
#         print("Substract")
#     elif option == "*":
#         print("Multiply")
#     elif option == "/":
#         print("Divide")
#     else:
#         print("Invalid Choice")
# mathematics("+")




# 7.Program to print 1 to 10 by using for loop
# def numbers(num):
#     for i in range(1,num+1):
#         print(i)
# numbers(10)




# 8.Program to print 10 to 1 by using for loop
# def numbers(num):
#     for i in range(num,0,-1):
#        print(i)
# numbers(10)




# 9.Program to print Hello 10 times
# def numbers(num):
#     for i in range(1,num+1):
#         print("Hello")
# numbers(10)




# 10.Program to print 1 to 10 by using while loop
# def numbers(num):
#     i = 1
#     while i<=num:
#         print(i)
#         i = i + 1
# numbers(10)




# 11.Program to print 10 to 1 by using while lopp
# def numbers(num):
#     i = num
#     while i>=1:
#         print(i)
#         i = i  - 1
# numbers(10)




# 12.Program to print the swapping of two numbers
# def swapping():
#     a = 10
#     b = 20
#     temp = a
#     a = b
#     b = temp
#     print("a is :" , a)
#     print("b is :" , b)
# swapping()




# 13.Program to find the given number is odd or even
# def oddeven(num):
#     if num % 2 == 0:
#         print("even")
#     else:
#         print("odd")
# oddeven(10)




# 14.Program to print the sum of numbers upto a limit
# def sum_numbers(num):
#     sum = 0
#     for i in range(1,num+1):
#         sum = sum + i
#     print(sum)
# sum_numbers(10)





# 15.Program to print even numbers upto a limit
# def even_numbers(num):
#     for i in range(2, num + 1):
#         if i % 2 == 0:
#             print(i)
# even_numbers(10)




# 16.Program to print the the given number is found or not found in an array
# def founds(num):
#     array = [10,20,30,40,50]
#     found  = False
#     for i in range(0,len(array)):
#         if num == array[i]:
#             found = True
#     if found == True:
#         print("yes number found")
#     else:
#         print("No number found")
# founds(30)





# 17.Program to find the count of numbers present in an array
# def counts(num):
#     array = [10, 20, 30, 10 , 10 , 100]
#     count = 0
#     for i in range(0, len(array)):
#         if num == array[i]:
#            count = count + 1
#     print(count)
# counts(10)





# 18.Program to find the sum of all values in the given array
# def array_sum():
#     array = [10, 20 , 30 , 40 , 50]
#     sum = 0
#     for i in range(0, len(array)):
#         sum = sum + array[i]
#     print(sum)
# array_sum()





# 19.Program to find the position of values in an array
# def array_position(num):
#     array = [ 10 , 20 , 30 , 40 , 50]
#     for i in range(0, len(array)):
#         if num == array[i]:
#             break
#     print( i + 1)
# array_position(30)




# 20.Program to find the largest number in an array
# def largest():
#     array = [100 , 90, 120, 40 ,10]
#     largest = 0
#     for i in range(0, len(array)):
#         if array[i] > largest: 
#             largest = array[i]
#     print("largest is :" , largest)
# largest()




# 21.Program to print the secondlargest number in an array
# def second_largest():
#     array = [10, 20, 120, 100, 40, 90]
#     largest = 0
#     secondlargest = 0
#     for i in range(0, len(array)):
#         if array[i] > largest:
#             largest = array[i]

#     for i in range(0, len(array)):
#         if largest == array[i]:
#             continue
#         else:
#             if array[i] > secondlargest:
#                 secondlargest = array[i]
#     print("secondlargest is :", secondlargest)
# second_largest()




# 22.Program to find the fibonocci series upto a limit
# def fibonocci(num):
#     a = 0
#     b = 1
#     print(a)
#     print(b)
#     for i in range(0, num + 1):
#         temp = a + b
#         print(temp)
#         a = b
#         b = temp
# fibonocci(5)



# 23.Program to find the factorial of the given number
# def factorial(num):
#     fact = 1
#     if num == 0:
#         print("factorial is :" , 1)
#     elif num <= 0:
#         print("factorial of the negative number is not possible")
#     else:
#         for i in range(1, num + 1):
#             fact = fact * i
#         print("factorial of the given number is :", fact)

# factorial(6)




# 24.Program to find the factors of the given number
# def factors(num):
#     for i in range(1, num + 1):
#         if num % i == 0:
#             print(i)
# factors(12)




# 25.Program to print the sum of digits of the given number
# def sumofDigits(num):
#     sum = 0
#     while num != 0:
#         rem = (num % 10)
#         sum = sum + rem
#         num = (num / 10)
#     print("sum is :", sum)

# sumofDigits(123)



# 26.Program to find the given number is paliendrome or not
# def paliendrome(num):
#     Num = num
#     result = 0
#     while num != 0:
#         rem = (num % 10)
#         result = (result * 10) + rem
#         num = (num // 10)
#     if Num == result:
#         print("Yes paliendrome")
#     else:
#         print("No paliendrome")

# paliendrome(121)




# 27.Program to find the given number is armstrong or not
# def armstrong(num):
#     Num = num
#     result = 0
#     while num != 0:
#         rem = (num % 10)
#         result = result + rem * rem * rem
#         num = (num // 10)
#     if Num == result:
#         print("Yes armstrong")
#     else:
#         print("No armstrong")
# armstrong(153)




# 28.Program to check the given number is prime or not
# def prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, num):
#         if num % i == 0:
#             return False
#     return True

# result = prime(19)
# print(result)



# 29.Program to print right triangle star pattern
# *
# * *
# * * *
# * * * *
# * * * * *

# def right_traingle(num):
#     for i in range(1, num + 1):
#         for j in range(1, i+1):
#             print("*" , end = " ")
#         print("")
# right_traingle(5)





# 30.Program to print inverted rioght triangle star pattern
# * * * * *
# * * * *
# * * *
# * *
# *

# def inverted_RightTriangle(num):
#     for i in range(num , 0, -1):
#         for j in range(1, i+1):
#             print("*" , end = " ")
#         print()

# inverted_RightTriangle(5)




# 31.Program to print mirrored right triangle star pattern
    #              *
    #           *  *
    #        *  *  *
    #     *  *  *  *
    #  *  *  *  *  *

# def mirroredRightTriangle(num):
#     for i in range(1, num + 1):
#         for k in range(1, (num-i)+1 ):
#             print( " ",end = " ")
#         for j in range(1, i+1):
#             print("*"  , end = " ")
#         print("")
# mirroredRightTriangle(5)






# 32.Program to print inverted mirrored right triangle star pattern
# * * * * *
#   * * * *
#     * * *
#       * *
#         *

# def inverted(num):
#     for i in range(num, 0, -1):
#         for k  in range(1, (num - i) + 1):
#             print(" " , end = "")
#         for j in range(1, i+1):
#             print("*"  , end = "")
#         print()
# inverted(5)





# 33.Program to print pyramid star pattern
#       *
#     * * *
#   * * * * *


# def pyramidStar(num):
#     for i in range(1, num + 1):
#         for k in range(1, (num - i) + 1):
#             print(" " , end = "")
#         for j in range(1, i+1):
#             print("*"  , end = "")
#         for l in range(2, i+1):
#             print("*", end = "")
#         print()
# pyramidStar(5)



# 34.Program to print inverted pyramid star pattern
# def invertedPyramidStar(num):
#     for i in range(num , 0, -1):
#         for k in range(1, (num - i) +1):
#             print(" ", end = "")
#         for j in range(1, i + 1):
#             print("*", end = "")
#         for l in range(2, i+1):
#             print("*", end = "")
#         print()
# invertedPyramidStar(5)



# 35.Program to print the pattern 
# 1
# 2 2
# 3 3 3 
# 4 4 4 4 
# 5 5 5 5 5 

# def pattern(num):
#     for i in range(1, num + 1):
#         for j in range(1, i+1):
#             print(i, end = " " )
#         print()
# pattern(5)






# 36.Program to print 
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# def pattern(num):
#     for i in range(1, num + 1):
#         for j in range(1, i+1):
#             print(j , end = " ")
#         print()
# pattern(5)




# 37.Program to print
# 1
# 1 1 
# 1 1 1
# 1 1 1 1
# 1 1 1 1 1



# def pattern(num):
#     for i in range(1, num +1):
#         for j in range(1, i+1):
#             print(1, end = " ")
#         print()
# pattern(5)




# 38.Program to print the square star pattern
# def squareStar(num):
#     for i in range(1, num + 1):
#         for j in range(1, num + 1):
#             print("*", end = "  ")
#         print()
# squareStar(5)



