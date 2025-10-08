#Example-1

class car():
    def __init__(self, color, model):
        self.color=color
        self.model=model

    def display_detais(self):
        print(self.color, self.model)


car_obj1=car("Blue", "dzire")
car_obj2=car("white", "innova")

car_obj1.display_detais()
car_obj2.display_detais()







