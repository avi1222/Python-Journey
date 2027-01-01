from functools import reduce
####### Lambda func #######
### General method ###

# def square(num):
#     return num*num

# x = int(input("Enter a number: "))
# y = square(x)
# print(y)

### Lamda Functions ###

# square = lambda x: "Cube is " + str(x*x*x)
# print(square(int(input("Enter a number: "))))

####### JOIN Method #######
# a = ["Avi", "Vilas", "Shinde"]
# final = "-".join(a)
# print(final)

####### FORMAT Method #######

# info = "My name is {} and I am {} years old".format("Avi","19")
# print(info)


####### MAP FILTER Method #######
#map
l = [1,2,3,4,5,6,7,8]

# square = lambda x: x*x

# sqList = map(square,l)
# print(list(sqList))
# for value in sqList: print(value) #Alternate

# #filter
# def even(n):
#     if n%2 == 0:
#         return True
#     return False

# even_nums = filter(even,l)
# print(list(even_nums))


####### REDUCE FUNCTIONS Method #######
sum = lambda a,b: a+b
sum_nxt = reduce(sum,l)
print(sum_nxt)