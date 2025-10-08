#Example-5
'''Bank account simulation

Create a class BankAccount with:

attributes account_number and balance

methods deposit(amount) and withdraw(amount)

Create an object and test deposit and withdrawal.'''


class Bank:
    def __init__(self, Account_number, Balance):
        self.Account_number = Account_number
        self.Balance = Balance

    def deposit(self):
        deposit_Ammount = int(input("enter the Credited amount"))
        self.Balance=  self.Balance + deposit_Ammount
        return "Deposited successfully"


    def withDraw(self):
        with_draw = int(input("enter the ammount debited"))
        print(self.Balance - with_draw)

    def display(self):
        print(self.Account_number, self.Balance)


Acc_holder1 = Bank("123", 5000)
print(Acc_holder1.Account_number, Acc_holder1.Balance)

Acc_holder2 = Bank("456", 10000)
print(Acc_holder2.Account_number, Acc_holder2.Balance)


print(Acc_holder2.deposit())
Acc_holder2.display()

#Acc_holder1.withDraw()

#print(Acc_holder2.Balance())



