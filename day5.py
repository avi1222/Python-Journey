# # Avi lang translator:
# # vowels = v

# def translate(phrase):
#     translation =""
#     for letter in phrase:
#         if letter in "AEIOUaeiou":
#             if letter.isupper():
#                 translation = translation + "V"
#             else:
#                 translation = translation + "v"
#         else:
#             translation = translation + letter
#     return translation

# print(translate(input("Enter a phrase: ")))

# # Try and except
# try:
#     val = 10/0
#     num = int(input("Enter a number: "))
#     print(num)
# except ZeroDivisionError as er:
#     print(er)
# except:
#     print("Invalid Input")

# employee_file = open("doc.txt","r")
# print(employee_file.readable())
# print(employee_file.read())
# print(employee_file.readline)
# print(employee_file.readlines())
# print(employee_file.readlines()[2])

# for employee in employee_file:
#     print(employee)

# employee_file.close() 
employee_file = open("doc.txt","a")
employee_file.write("Tony - Engineer")
employee_file.close()

# Wrirte function writes the file from scratch
#Can make new file with it