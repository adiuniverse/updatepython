# Tuple
# 1.To print the tuple in python
tuple1 = ("apple", "orange","grapes")
print(tuple1)


# 2.To find the lenght of the tuple in python
tuple1 = ("apple","orange","grapes")
print(len(tuple1))


# 3.To access the values in tuples in python
tuple1 = ("apple","mango","orange")
print(tuple1[0])

# 4.To join two tuples in python
tuple1 = ("hello","hai")
tuple2 = (1,2,3,4,)
tuple3 = tuple1 + tuple2
print(tuple3)
print(tuple2[3])


# 5.To print all the values in tuple by using for loop
tuple1 = ("apple","mango","orange")
for i in tuple1:
    print(i)


# 6.To delete tuple completely by using del method
tuple1 = ("apple", "mango", "orange")
del tuple1
print(tuple1)
