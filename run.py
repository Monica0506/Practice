# Dunder __builtin__, __init__

a = 100
print("a:", a)

message = "hello world"
print(message)
a = "i need"
print(a)
my = "hello world"
print(my)

message2 = "PYTHON: everything is object"
print(message2)

results = type(message2)
print(results)

"""In python there builtin tools:
(1)TYPES > INT FLOAT STR LIST DICT
(2) FUNCTION> print(), len(), input(),type()
(3)CONSTANTS >True False None

"""
print(dir(__builtins__))
