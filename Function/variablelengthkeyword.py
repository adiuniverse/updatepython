# Variable length keyword arguments
def details(**kwargs):
    print(kwargs)
    for i in kwargs:
        print(i, kwargs[i])
details(name = "ramu", age = 19)
details(name ="somu" , age = 21)
