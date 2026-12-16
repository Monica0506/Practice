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


# DEFINE - BUILD
# def greet(smth):
#   pass


def greet(a):
    print(f"how do you do , {a}")


# CALL-execute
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
