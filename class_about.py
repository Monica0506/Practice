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

    @classmethod
    def explain(cls):
        print("Class:static")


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


Person.explain()


class Car:
    # state
    description = "this class makes cars"

    # constructor
    def __new__(cls, *args):
        print("*-new-*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"{self.name} has been started")

    def stop_engine(self):
        print(f"{self.name}engine has been stopeed")

    def __str__(self):
        return f"{self.name} was produced in {self.year} year"

    def __call__(self, *args, **kwds):
        print("bu uje function")
     def __add__(self, other):
         print()  

my_car = Car("ferrari", 2025)
my_car.start_engine()
my_car.stop_engine()

print("=====")
ur_car = Car("tayota", 2026)
print(ur_car)

ur_car()  # as a function
