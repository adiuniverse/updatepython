# Python Dictionary
# 1.To print dictionary in python
dict1 = {
    "name":"ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
print(dict1)


# 2.To find the lenght of the dictionary
dict1 = {
    "name":"ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
print(len(dict1))


# 3.To access the values from dictionary
dict1 = {
    "name" :"ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
print(dict1["age"])


# 4.To change the values in dictionary
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
dict1["age"] = 20
print(dict1)


# 5.To add the values in dictionary
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
dict1["address"] = "calicut"
print(dict1)


# 6.To remove values from dictionary by using pop method
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
dict1.pop("email")
print(dict1)


# 7.To clear all values in dictionary by using clear method
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
dict1.clear()
print(dict1)

# 8.To print keys in dictionary by using for loop 
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
for i in dict1:
    print(i)


# 9.To print values in dictionary by using for loop
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
for i in dict1:
    print(dict1[i])


# 10.To print all keys and values in dictionary by using item method in for loop
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
for i,j in dict1.items():
  print(i,j)



# 11.To delete dictionary completely by using del method
dict1 = {
    "name" : "ramu",
    "age":19,
    "email":"ramu@gmail.com"
}
del dict1
print(dict1)