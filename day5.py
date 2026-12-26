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

# Try and except
try:
    num = int(input("Enter a number: "))
    print(num)
except:
    print("Invalid Input")