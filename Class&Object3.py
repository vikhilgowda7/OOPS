#Example 3
'''Constructor practice

Create a class Student that takes name and grade as input when creating an object.

Print the student’s details.'''

class student:
    def __init__(self, name, grade):
        self.name=name
        self.grade=grade

    def Display_details(self):
        print("The name: ",self.name,"the grade: ", self.grade)

        #return self.name, self.grade

st1=student("vikhil","A")
#print(st1.Display_details())
st1.Display_details()
