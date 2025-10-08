#Example-4
'''Class with multiple methods

Create a class Calculator with methods add, subtract, multiply, and divide.

Create an object and use it to perform different operations.'''

class Calculator:
    def __init__(self, a, b, c=10):
        self.a = a
        self.b = b
        self.c = c

    def add(self):
        print("sum is : ", self.a + self.b + self.c)

    def subtract(self):
        sub= self.a - self.b - self.c
        return sub

    def multiply(self):
        print(self.a * self.b * self.c)

    def divide(self):
        return self.a / self.b / self.c

obj1=Calculator(1,2,3)
obj1.add()

obj2=Calculator(4,5)
print(obj2.subtract())

obj2.multiply()

print(obj2.divide())
