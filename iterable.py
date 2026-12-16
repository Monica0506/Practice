print("====iterable objects and range======")

# Iterable objects => string
#  dict
# tuple= ( banana, apple , orange) color(255, 0, 0)

# list []
#  range [0, 10)
#  map
#  filter

range_obj = range(3)  # [0,3)
print("range_obj:", range_obj)


# for i in range(0, 10, 2):
#   print(i)


for letter in "MIT":
    print(f"the letter", {letter})
for ele in range_obj:
    print(f"the element:{ele}")


print("=====dict=====")
# dict is json object

person = {"name": "Justin", "age": 25, "single": True}
person_obj = dict(name="justin", age=34, single=True)
print(f"the person{person}")
print(f"thhe person_obj:{person_obj}")


# method:get()
# name=person_obj[name]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"the name:{name}, hobby: {hobby} and balance:{balance}")

del person_obj["single"]


for key in person_obj:
    print(f"the key:{key}")

for key in person_obj:
    print(f"the key:{key} => value {person_obj[key]}")
