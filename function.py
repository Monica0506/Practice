"""FUNCTIONS
1. DEFINE VS CALL
2.PARAMETR VS ARGUMENT
3.KEYWORD AND DEFAULT ARGUMENTS
4. SCOPE
"""

print("=====DEFIN VS CALL======")
# build in function > print() type()
# function - reusable block of code
# instead of using {} blocks as java python uses indentation


# DEFINE - BUILD parametr
# def greet(smth):
#   pass


def greet(a):
    print(f"how do you do , {a}")


# CALL-execute (arguments)
greet("Martin")  # satrma satr tushmasa call ishlamaydi


# return or void fucntions
# this is voide function result is none
def greeting(b):
    print(f"how do you do , {b}")


result1 = greeting("Martin")
print(result1)


# return function
def greetings(c):
    print("greeting is excuteed")
    return f"hi {c}"


result2 = greetings("justin")
print(result2)


print("=====keywords and defaults arguments======")


def give_greet(name, age=26):
    print("give_greet is executed")
    return f"hi {name}, u are {age} years old"


# keywords is not important  i think
result3 = give_greet(name="justin", age=28)
print("result3", result3)

print("=====scope======")

b = 100


def calculate(a, b):
    c = a * b
    print(f"the c value is {c}")


calculate(5, 50)
