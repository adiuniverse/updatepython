# Scope of Variables in Python
# 1.Global variable


value = 10
def sample():
    print (value)
sample()



# 2.Local variable
def sample():
    value = 20
    print(value)
sample()



# 3.Both global and local variable

value = 10
def sample():
    value = 30
    print(value)
sample()
print(value)



# 4.Exceptional case
# locally
def sample():
    value = 10
    value = value + 1
    print(value)
sample()



# globally
value = 10
def sample():
    value = value + 1
    print(value)
sample()




