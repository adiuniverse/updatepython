# 1.To print 1 to 10 by using while loop
i = 1
while(i <= 10):
    print(i)
    i = i+1



# 2.To print 10 to 15 by using while loop
i = 10
while i <= 15:
    print(i)
    i = i + 1



# 3.To print 10 to 1 by using while loop
i = 10
while i>=1:
    print(i)
    i = i-1


# 4.To print 15 to 5 by uisng while loop
i = 15
while i >= 5:
    print(i)
    i = i - 1


# 5.Program to print right triangle star pattern
num = int(input("enter the rows"))
i = 1
while(i<=num):
    j = 1
    while j<=i:
        print("*"  , end = " ")
        j = j + 1
    print("")
    i= i+ 1



# 6.Program to print inverted right triangle star pattern
num = int(input("enter the rows"))
i = num
while i>=1:
    j = 1
    while j<=i:
        print("*" , end = " ")
        j = j + 1
    print()
    i = i - 1



# 7.Program to print mirrored right triangle star pattern
num = int(input("enter the rows"))
i = 1
while i<=num:
    k = 1
    while k<=num - i:
        print(" " , end = "")
        k = k +1
    j = 1
    while j<=i:
        print("*" , end = "")
        j = j+ 1

    print()
    i = i + 1




# 8.Program to print inverted mirrored right triangle star pattern
num = int(input("enter the rows"))
i = num
while i>=1:
    k = 1
    while k<=num - i:
        print(" "  , end = "")
        k = k + 1
    j = 1
    while j<=i:
        print("*" , end = "")
        j = j + 1
    print()
    i = i - 1




# 9.Program to print pyramid star pattern
num = int(input("enter the rows"))
i = 1
while i<=num:
    k = 1
    while k<=num - i:
        print(" " , end = "")
        k = k+ 1
    j = 1
    while j<=i:
        print("*" , end = "")
        j = j + 1
    l = 2
    while l<=i:
        print("*" , end = "")
        l = l + 1
    print()

    i = i + 1



# 10.Program to print inverted pyramid star pattern
num = int(input("enter the rows"))
i = num
while i>=1:
    k = 1
    while k<=num - i:
        print(" " , end = "")
        k = k + 1
    j = 1
    while j<=i:
        print("*" , end = "")
        j = j + 1
    l = 2
    while l<=i:
        print("*" , end = "")
        l = l + 1
    print()
    i = i - 1



