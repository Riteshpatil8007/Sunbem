#Create a class 
#BankAccount with:account number balance 
#Add methods to deposit and withdraw money
class BankAccount:
    def __init__(self,account_no:int,balance:int):
        self.account_no=account_no
        self.balance=balance

    def deposit(self,amount):
        self.amount=self.balance+amount

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
            

        else:
            print(f"balance is low")
    def print_details(self):
            print(f"account_no :{self.account_no}")
            print(f"balance : {self.balance}")        

b1=BankAccount(104,100)
b1.deposit(100)
b1.withdraw(30)   
b1.print_details()         




        