from math import *
# Strings
my_name = "Avi"
my_age = 19
print("Hello my name is " + my_name + " and I am " + str(my_age) + " years old.")
print("V is at index " + str(my_name.index("v")))
print("At 0 index " + str(my_name[0]))
print(my_name.upper())
print(my_name.lower())
# \ part of escape sequence
print("hello\nworld \n\"hello world\"")
print("hello\tworld")
print("hello\b world")
print("hello\rworld")
print("hello\fworld")
print("hello\\world")
print(my_name.replace("A", "a"))
print(my_name.split("v"))
print(my_name.startswith("A"))
print(my_name.endswith("i"))
print(my_name.isalpha())
print(my_name.isdigit())
print(my_name.islower())
print(my_name.isupper())
print(my_name.upper().isupper())

# Numbers
my_num = 5
print(str(my_num) + " is my favorite number")
print(abs(-5))
print(pow(3, 2))
print(max(4, 6))
print(min(4, 6))
print(round(3.7))
print(floor(3.7))
print(ceil(3.7))
print(sqrt(36))
print(3 ** 4) # 3 to the power of 4
print(2 + 3)
# print(2 - 3)
# print(2 * 3)
# print(2 / 3)
# print(2 ** 3)
# print(2 % 3)
# print(2 // 3)

# Input from user
name = input("Ennter your name: ")
print("Hello " + name + "!")