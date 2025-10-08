#Example-2
'''Class with a method

Create a class Dog with attributes name and age.

Add a method bark() that prints "Woof! Woof!".

Create an object and call the method.'''

class Dog:
    def __init__(self, name, age):
        self.name=name
        self.age=age

    def bark(self):
        return("Woof! Woof!")

my_dog = Dog("jonny", "12")
print(my_dog.name,my_dog.age)

my_dog.bark()
print(my_dog.bark())
