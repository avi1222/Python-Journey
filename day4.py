# if else
is_adult = True
is_man = True
if is_adult and is_man:
    print("You are an adult male.")
elif is_adult and not is_man:
    print("You are an adult female.")
else:
    print("You are not an adult nor a male.")

def max(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

max_value = max(2,4,5)
print("The maximum value is:", max_value)
