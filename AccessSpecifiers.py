class Encapsulation:
    __Bankname= "HDFC"

    def __init__(self, acc_no, Name, balance):
        self.acc_no = acc_no
        self.Name = Name
        self.balance = balance

    def __display(self):
        print(self.acc_no, self.Name, self.balance)

    def Withdraw(self):
        withdraw= int(input("enter withdraw amount"))
        self.balance = self.balance - withdraw
        print(self.balance)



A1= Encapsulation(111, 'vikhil', 50000)
A1._Encapsulation__display()

print(A1._Encapsulation__Bankname)
A1.Withdraw()



