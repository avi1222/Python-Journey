class Animal:
    group = "Mammal"  # class variable

    def __init__(self, name, species):
        self.name = name # instance variable
        self.species = species



#instance method
    def hello(self):
        print(f"Hello, I am a {self.species} species and my name is {self.name}, I am a {self.group} group animal")

#class method 
# It is a method which is bound to the class and not the object of the class. 
# It captures the location of the class and not the object instance.
# It can modify a class state that applies across all instances of the class.
# It takes cls as first parameter which points to the class and not the object instance.
    @classmethod #class method decorator
    def make_sound(cls):
        print(f"Animal sound, {cls.group}")
        # print(f"Hello, I am a {self.species} species and my name is {self.name}, I am a {self.group} group animal") --> cant work because self is not in class its in instance method(function)

#staticmethod 
# It is a method which is bound to the class and not the object of the class.
# It does not take self or cls as first parameter. It can neither modify object state nor class state. 
# It is present in a class because it makes sense for it to be present in that class.
# It is a utility function which performs a task in isolation.
    @staticmethod #static method decorator
    def get_info():
        print("This is an animal class")



#testing the class

obj1 = Animal("Dog", "Canine")
print(obj1.name)  # accessing instance variable
print(obj1.species)  # accessing instance variable
print(Animal.group)  # accessing class variable
obj1.make_sound()  # accessing class method
obj1.get_info()  # accessing static method
obj1.hello()  # accessing instance method