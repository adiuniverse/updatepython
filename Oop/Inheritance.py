# Inheritance



# Parent class
class Person:
    def __init__(self , name , contact):
        self. name = name
        self.contact = contact
    
    def address(self):
        print(self.name , self.contact)


# child class
class Doctor(Person):
    pass

class Patiant(Person):
    pass


doc1 = Doctor("ramu" , 87687687)
pat1 = Patiant("somu" , 80989)


doc1.address()
pat1.address()