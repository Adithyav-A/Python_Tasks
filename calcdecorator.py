def my_decorator(func):
    return func
print("Starting the Calculation!")
@my_decorator
def addition():
    return a+b
a=20
b=30
print("The Sum is :",a+b)
def multiplication():
    return a*b
a=20
b=30
print("The Sum is :",a*b)