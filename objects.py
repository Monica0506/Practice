"""OBJECTS
1 what is the objects
2 iterable objects and range
3 dict
4 error handling system
"""

print("====what is the objects======")
# objects have their own state and method properties
# everything is objects in pythton

import array  # package/module
import math
from math import ceil

print(type("hello worldd"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))


# paradigm =>functional programming and oop
# oop has 4 concepts => Abstracrtion | encapsulation | inheritance| polimorpysm


result1 = math.ceil(97.7)
print("result1", result1)

result2 = math.ceil(12.12)
print(result2)


print("=====error handling=====")

car_dict = dict(name="tayota", year=2026, electric=True)


try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["origin"]
    print(result)
except KeyError as err:
    print("no origin state property found:", err)

except Exception as err:
    print("Error is ", err)

except AttributeError as err:
    print("no speed  attribute property found:", err)
else:
    print("exexuted successfully without errors")
finally:
    print("final closing logic")
