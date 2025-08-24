# 1.To find the given number is negative positive or zero
num = int(input("enter your number"))
if num > 0:
    print("Your number is positive")
elif(num< 0):
    print("Your number is negative")
else:
    print("Your number is zero")



# 2.To check you are eligible for vote
age = int(input("enter your age"))
if  age>=18:
    print("You are eligible for vote")
else:
    print("You are not eligible for vote")



# 3.To print your grades based on marks 
marks = int(input("enter your marks"))
if marks >= 90:
    print("Outstanding")

elif marks >=80:
    print("Excellent")

elif marks >= 70:
    print("Very Good")

elif marks >= 60:
    print("Good")

elif marks >= 50:
    print("Average")

else:
    print("You are failed")


# 4.To print all days
day = 1
if day == 1:
    print("Today is monday")
elif day == 2:
    print("Today is tuesday")
elif day == 3:
    print("Today is wednesday")
elif day == 4:
    print("Today is thursday")
elif day == 5:
    print("Today is friday")
elif day == 6:
    print("Today is saturday")
elif day == 7:
    print("Today is sunday")
else:
    print("Undefined")