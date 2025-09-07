# 1.Program to find the largest number between two numbers
# num1 = int(input("enter your first number"))
# num2 = int(input("enter your second number"))
# if num1 > num2:
#     print("num1 is largest")
# else:
#     print("num2 is largest")



# 2.Program to find the largest number between three numbers
# num1 = int(input("enter your first number"))
# num2 = int(input("enter your second number"))
# num3 = int(input("enter your third number"))
# if num1 > num2:
#     print("num1 is largesr")
# elif num2 > num3:
#     print("num2 is larger")
# else:
#     print("num3 is larger")




# 3.Program to find the sum of two numbers
# num1 = int(input("enter your first number"))
# num2 = int(input("enter your second number"))
# sum = num1 + num2
# print("sum is :", sum)



# 4.Program to find the sum and average of three numbers
# num1 = int(input("enter your first number"))
# num2 = int(input("enter your second number"))
# num3 = int(input("enter your third number"))
# sum = num1 + num2 + num3
# print("sum is :" , sum)
# average = sum / 3
# print("average is :" , average)



# 5.Program to print the food menu 
# menu = int(input("enter your options"))
# if menu == 1:
#     print("You ordered sadhya")
# elif menu == 2:
#     print("You ordered biriyani")
# elif menu == 3:
#     print("You ordered vegbiriyani")
# else:
#     print("You ordered nothing")




# 6.Program to print the mathematical operations
# options = input("enter your options")
# if options == "+":
#     print("Positive")
# elif options == "-":
#     print("negative")
# elif options == "*":
#     print("multiply")
# elif options == "/":
#     print("division")
# else:
#     print("Invalid choice")



# 7.Program to print 1 to 10 by using for loop
# for i in range(1, 11, 1):
#     print(i)



# 8.Program to print 10 to 1 by using for loop
# for i in range(10, 0, -1):
#     print(i)



# 9.Program to print hello 10 times by using for loop
# for i in range(1, 11, 1):
#     print("Hello")



# 10.Program to print 1 to 10 b y using while loop
# i = 1
# while i<=10:
#     print(i)
#     i = i + 1



# 11.Program to print 10 to 1 by using while loop
# i = 10
# while i>=1:
#     print(i)
#     i = i - 1




# 12.Program to find the swapping of two numbers
# a = 10
# b = 20
# temp = a
# a = b
# b = temp
# print("a is :" , a)
# print("b is :", b)




# 13.Program to find the given number is odd or even
# num = int(input("enter your number"))
# if num % 2 == 0:
#     print("even")
# else:
#     print("odd")



# 14.Program to find the sum of numbers upto a limit
# num = int(input("enter your number"))
# sum = 0
# for i in range(1, num + 1):
#     sum = sum + i
# print("sum is :", sum)



# 15.Program to find the even numbers upto a limit
# num = int(input("enter your number"))
# for i in range(1,num+1):
#     if i % 2 == 0:
#         print(i)



# 16.Program to found or not found a value in array
# array = [10, 20, 30, 40, 50]
# num = int(input("enter your number"))
# found = False
# for i in range(0, len(array)):
#     if num == array[i]:
#         found = True
# if found == True:
#     print("Yes number found")
# else:
#     print("No number found")




# 17.Program to count how many times a number is found in the given array
# array = [10, 20, 30, 10 , 10]
# num = int(input("enter your number"))
# count = 0
# for i in range(0, len(array)):
#     if num == array[i]:
#         count = count + 1
# print("count is :", count)




# 18.Program to find the sum of all values in an array
# array = [10, 20, 30, 40, 50]
# sum = 0
# for i in range(0, len(array)):
#     sum = sum + array[i]
# print("sum is :" , sum)




# 19.Program to find the position of values in an array
# array = [10, 20, 30, 40, 50]
# num = int(input("enter your number"))
# for i in range(0, len(array)):
#     if num == array[i]:
#         break
# print("postion of the number is :", (i + 1))




# 20.Program to find the largest number in an array
# array = [10, 20 , 30, 120, 100, 90]
# largest = 0
# for i in range(0, len(array)):
#     if array[i]  > largest:
#         largest = array[i]
# print("largest is :" , largest)



# 21.Program to find the secondlargest number in an array
# array = [10, 20, 100, 120, 90,91]
# largest = 0
# secondlargest = 0
# for i in range(0, len(array)):
#     if array[i] > largest :
#         largest = array[i]

# for i in range(0, len(array)):
#     if largest == array[i]:
#         continue
#     else:
#         if array[i]  > secondlargest:
#             secondlargest = array[i]
# print("secondlargest is :" , secondlargest)




# 22.Program to find the sum of digits of the given number
# num = int(input("enter your number"))
# sum = 0
# while(num != 0):
#     rem = (num % 10)
#     sum = sum + rem
#     num = (num // 10)
# print("sum is :" , sum)





# 23.Program to check the given number is paliendrome or not
# num =  int(input("enter your number"))
# Num = num
# result = 0
# while(num != 0):
#     rem = (num % 10)
#     result = (result * 10)  + rem
#     num = (num // 10)
# if Num == result:
#     print("Yes paliendrome")
# else:
#     print("No paliendrome")



# 24.Program to find the given number is armstrong or not
# num = int(input("enter your number"))
# Num = num
# result = 0
# while num != 0:
#     rem = (num % 10)
#     result = result + rem * rem * rem
#     num = (num // 10)
# if Num == result:
#     print("Yes armstrong")
# else:
#     print("No armstrong")




# 25.Program to check the given number is prime or not
# def Prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, num):
#         if num % i == 0:
#             return False
#     return True
# result = Prime(19)
# print(result)



# 26.Program to find the fibonocci series of the number upto a limit
# num = int(input("enter your number"))
# a = 0
# b = 1
# print(a)
# print(b)
# for i in range(0, num + 1):
#     temp = a + b
#     print(temp)
#     a = b
#     b = temp





# 27.Program to find the factorial of the given number
# num  = int(input("enter your number"))
# fact = 1
# if num == 0:
#     print("Factorial of the given number is : 1")
# elif num <0:
#     print("Factorial of the given number is not possible")
# else:
#     for i in range(1, num + 1):
#         fact = fact * i
#     print("Factorial of the given number is :" , fact)






# 28.Program to find the factors of the given number
# num = int(input("enter your number"))
# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i)




# 29.Program to print right triangle star pattern
# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for j in range(1, i+1):
#         print("*" , end = " ")
#     print()




# 30.Program to print inverted right triangle star pattern
# num = int(input("enter the rows"))
# for i in range(num , 0, -1):
#     for j in range(1, i+1):
#         print("*"  , end = " ")
#     print()




# 31.Program to print mirrored right triangle star pattern
# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for k in range(1, (num - i) +1):
#         print(" " , end = "")
#     for j in range(1, i+1):
#         print("*" , end = "")
#     print()




# 32.Program to print inverted mirrored right triangle star pattern
# num = int(input("enter the rows"))
# for i in range(num , 0, -1):
#     for k in range(1, (num - i)+1):
#         print(" " , end = "")
#     for j in range(1, i+1):
#         print("*" , end = "")
#     print()




# 33.Program to print pyramid star pattern
# num = int(input("enter the rows"))
# for i in range(1, num + 1 ):
#     for k in range(1, (num - i) + 1):
#         print(" " , end = "")
#     for j in range(1, i+1):
#         print("*"  , end = "")
#     for l in range(2 , i+1):
#         print("*" , end = "")
#     print()



# 34.Program to print inverted pyramid star pattern
# num = int(input("enter the rows"))
# for i in range(num, 0, -1):
#     for k in range(1, (num - i)+1):
#         print(" " , end = "")
#     for j in range(1,i+1 ):
#         print("*" , end = "")
#     for l in range(2, i+1):
#         print("*" , end = "")
#     print()




# 35.Program to print the pattern
# 1
# 1 1
# 1 1 1
# 1 1 1 1
# 1 1 1 1 1


# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for j in range(1, i+1):
#         print("1" , end = " ")
#     print()


# 36.Program to print the pattern
# 1
# 2 2 
# 3 3 3
# 4 4 4 4 
# 5 5 5 5 5 

# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for j in range(1, i+1):
#         print(i , end = " ")
#     print()




# 37.Program to print the pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5


# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for j in range(1, i+1):
#         print(j , end = " ")
#     print()




# 38.Program to print the square star pattern
# num = int(input("enter the rows"))
# for i in range(1, num + 1):
#     for j in range(1, num + 1):
#         print("*" , end = " ")
#     print()

