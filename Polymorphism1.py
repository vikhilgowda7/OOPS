class Polymorphism1:

    '''def __init__(self, a,b):
        self.a = a
        self.b = b  '''

    def Add(self,a,b):
        print(a+b)

    def Add(self,a,b,c):
        print(a+b+c)

A1=Polymorphism1()
A1.Add(1,2)

