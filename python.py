# Simple function
def greet(name):
    print("Hello,", name)


# Polymorphism base class
class Speaker:
    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")


# Simple class (now implements Speaker)
class Person(Speaker):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say_hello(self):
        print("Hi, my name is", self.name)

    def speak(self):
        self.say_hello()


class Dog(Speaker):
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(self.name, "says: Woof!")


# Using the function
greet("Alice")

# Creating an object (instance of the class)
p1 = Person("Bob", 25)

# Using the object
p1.say_hello()
print("Age:", p1.age)

# Polymorphism demo: different objects, same interface
objects = [Person("Carol", 30), Dog("Rex")]
for obj in objects:
    obj.speak()
