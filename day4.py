# # if else
# is_adult = True
# is_man = True
# if is_adult and is_man:
#     print("You are an adult male.")
# elif is_adult and not is_man:
#     print("You are an adult female.")
# else:
#     print("You are not an adult nor a male.")

# def max(a,b,c):
#     if a>=b and a>=c:
#         return a
#     elif b>=a and b>=c:
#         return b
#     else:
#         return c

# max_value = max(2,4,5)
# print("The maximum value is:", max_value)

# def calculator(a,b,op):
#     if op == "+" or op == "1":
#         return a+b
#     elif op == "-" or op == "2":
#         return a-b
#     elif op == "*":
#         return a*b
#     elif op == "/" or op == "4":
#         if b != 0:
#             return a/b
#         else:
#             return "Error: Division by zero"
#     elif op == "5":
#         return "Exiting the calculator."
#     else:
#         return "Error: Invalid operator"

# while True:
#     a = float(input("Enter first number: "))
#     b = float(input("Enter second number: "))
#     operator = input("Enter operator (+, -, *, /): or 1 for addition, 2 for subtraction, 3 for multiplication, 4 for division, 5 to exit: ")
#     result = calculator(a, b, operator)
#     print("Result: ", result)

# # weekdays
# # syntax: dictionary_name = {key1: value1, key2: value2, ...}
# # syntax: dictionary_name.get(key, default_value)
# weekdays = {
#     1: "Monday",
#     2: "Tuesday",
#     3: "Wednesday",
#     4: "Thursday",
#     5: "Friday",
#     6: "Saturday",
#     7: "Sunday"
# }
# print("Weekdays:")

# print(weekdays.get(1, "Invalid day/key")) 

# secret_number = 7
# guess = int(input("Guess the secret number (between 1 and 10): "))
# guess_count = 0
# guess_limit = 3
# out_of_guesses = False
# while secret_number != guess and not out_of_guesses:
#     if guess_count < guess_limit:
#         guess = int(input("Guess the secret number (between 1 and 10): "))
#         guess_count += 1
#     else:
#         out_of_guesses = True

# if not out_of_guesses:
#     print("Congratulations! You guessed the secret number.")
# else:
#     print("Sorry, you're out of guesses.")

# friends = ["Alice", "Bob", "Charlie", "David"]
# for num in range(1,5):
#     print(num)

# for friend in friends:
#     print(friend)

# for friend in range(len(friends)):
#     print(friends[friend])

# def to_pow(base,expo):
#     result = 1
#     for i in range(expo):
#         result *= base
#     return result
# print(to_pow(2,3))
number_grid = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [0]
]

print(number_grid[0][0]) #Output: 1
print(number_grid[1][2]) #Output: 6
print(number_grid[2][1]) #Output: 8
print(number_grid[3][0]) #Output: 0

for row in number_grid:
    for col in row:
        print(col)