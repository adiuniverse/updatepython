# 1.To print a string in python
str = "Learn Python"
print(str)


str= 'Learn Python'
print(str)


# 2.To find the lenght of the string in python
str = "Learn Python"
print(len(str))


# 3.To access the values in strings in python
str = "Learn Python"
print(str[0])
print(str[11])
print(str[0:6])
print(str[6:12])
print(str[-1])
print(str[-2])
print(str[-12])
print(str[-6])
print(str[-1:])


# 4.To change the values in strings to upper in python
str = "learn python"
print(str.upper())


# 5.To change the values in strings to lower in python
str = "LEARN PYTHON"
print(str.lower())

# 7.To print the space in strings in python
str = "Learn      Python"
print(str.strip())


# 8.To replace the values in strings in python
str = "Learn Python"
print(str.replace("L","J"))

# 9.Joining two strings in python
str1 = "Learn"
str2 = "Python"
str3 = str1 + str2
print(str3)


# 10.String format
# By using string format method to change the name to john
str1 = "My name is ajith, Iam 50 years old"
print(str1)
name = "john"
str1 = "My name is {}, Iam 50 years old"
print(str1.format(name))