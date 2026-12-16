"""CLASS
1.What is class
2.ordinary vs static properties
3.special methods

"""

print("=====What is class=====")

# class -blueprint for  object creation!
# structure > state constructor method


class Person:
    # state
    message = "class static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"the{self.name} says: how do you do")

    def say_age(self):
        print(f"{self.name} says i am {self.age}!")


person1 = Person("Justin", 25)
person2 = Person("Murtin", 35)
person3 = Person("John", 22)


# ordinary state
print("person1.name", person1.name)

# ordinary method
person1.introduce()
person1.say_age()

print("=====ordinary va static properties")

# state static
new_message = Person.message
print(new_message)
