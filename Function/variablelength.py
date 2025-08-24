# Variable length
def add(*args):
    result = 0
    for i in args:
        result = result + i
    print(result)
add(10,20,30,40)




def printdetails(*items):
    for item in items:
        print(item)
printdetails("computer", "laptop", "mobilephone")