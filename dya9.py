#### OOPS ####
## Class
# class car:
#     a = 12
#     def hello():
#         print("hello")

# print(car.a) # accessing class variable/attribute
# print(car.hello()) # accessing class function/method
 
## Object
class laptop:
    name = "Avi"
    def create(self):
        print("Laptop created")

lap1 = laptop() # creating object
print(lap1.name) # accessing class variable/attribute
lap1.create() # accessing class function/method
