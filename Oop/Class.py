# Class and Objects
class Cars:  # create the class
    def __init__(self, name , price , color):
        self. name = name
        self.price = price
        self.color = color  # create the properties

    def Start(self):
        print(self.name + "Engine Started")  #create the functions 


car1 = Cars("maruthi" , 1000, "red")  #create the objects
car2 = Cars("innova" , 2000, "green")



print(car1. name , car1. price , car1. color)  # print the properties
print(car2 . name , car2 .price ,  car2.color)



print(car1 . name)
print(car1 . price)
print(car1 . color )


print(car2.name)
print(car2.color)
print(car2.price)   # print the properties


car1.Start()  # call the method
car2.Start()



car1.color = "yellow"  # change the color of the car1
print(car1.color)


del car1.price  # delete the price of the car
print(car1.price)


        