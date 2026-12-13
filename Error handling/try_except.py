color ="Green"
try:
    print(color)
    print(len(color))

except NameError:
    print("check the variable name")
except TypeError: 
    print("tyeerror")   

    # we can use only except if we cant know the type of error