# List
# 1.To print the list in python
list1 = ["Tomato","Onion","Carrot"]
print(list1)


# 2.To print the lenght of list in python
list1 = ["Tomato","Onion","Carrot"]
print(len(list1))

# 3.To access the values in list in python
list1 = ["Tomato", "Onion", "Carrot"]
print(list1[0])


# 4.To change the values in list in python
list1 = ["Tomato","Onion","Carrot"]
list1[0]  = "Papaya"
print(list1)


# 5.To print the values in list in python by using for loop
list1 = ["Tomato","Carrot","Onion"]
for i in list1:
    print(i)


# 6.To add the values in list by using append method.. here values are added at the ends of the list
list1 = ["Tomato","Onion","Carrot"]
list1.append("Cabbage")
list1.append("Beetroot")
print(list1)


# 7.To add the values in list by using insert method.. here  new values that can be added at the place we like in list
list1 = ["Tomato","Onion","Carrot"]
list1.insert(0,"papaya")
list1.insert(1,"Beetroot")
print(list1)


# 8.To remove the values in list by using remove method
list1 = ["Tomato", "Onion", "Cabbage"]
list1.remove("Tomato")
print(list1)

# 9.To remove all the values in list by using clear method
list1 = ["Tomato" , "Onion", "Carrot"]
list1.clear()
print(list1)

# 10.
mark = [10,"hello",20,30,40,50]
student = ["ramu", "somu", "meenu"]
print(mark[0:])
print(mark[0:2])
print(mark[-1])
print(mark*3)
print(mark + student)


# 11.To delete list completely by using del method
list1 = ["Tomato", "Onion", "Cabbage"]
del list1
print(list1)