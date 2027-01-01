#### OOPS ####
## Class
# class car:
#     a = 12
#     def hello():
#         print("hello")

# print(car.a) # accessing class variable/attribute
# print(car.hello()) # accessing class function/method
 
## Object
# class laptop:
#     name = "Avi"
#     def create(self):
#         print("Laptop created")

# lap1 = laptop() # creating object
# print(lap1.name) # accessing class variable/attribute
# lap1.create() # accessing class function/method


# class Building:
#     def __init__(self,wing,floor,room): 
#         ## __init_ is constructor which will run everytime when Building class is called. whether you call it or not. 
#         # It will run automatically when class is called.
#         # It's a function which will initialize the class.
#         # It will take self as first parameter and other parameters as per requirement. 
#         # It will assign the values to the class variables.
#         ## self is a reference(location) to the current instance(object) of the class
#         self.wing = wing
#         self.floor = floor
#         self.room = room

# avi = Building("A",3,7)
# atharva = Building("B",4,8)
# print(avi.wing)
# print(atharva.floor)