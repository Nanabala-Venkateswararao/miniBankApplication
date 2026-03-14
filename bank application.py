import sys

class Customer:
    bankname = "VENKY NAIDU"

    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("The Balance After Deposit:", self.balance)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Funds ... cannot perform this operation")
            return
        self.balance = self.balance - amount
        print("The Balance After Withdraw:", self.balance)


print("Welcome to", Customer.bankname)

name = input("Enter Your name: ")
c = Customer(name)

while True:
    print("\nd - Deposit")
    print("w - Withdraw")
    print("e - Exit")

    option = input("Choose Your Option: ").lower()

    if option == 'd':
        amount = float(input("Enter amount to deposit: "))
        c.deposit(amount)

    elif option == 'w':
        while True:
            amount = float(input("Enter amount to withdraw: "))
            if not (amount > 0 and amount % 100 == 0):
                print("Amount should be multiples of 100")
            else:
                break
        c.withdraw(amount)

    elif option == 'e':
        print("Thanks for Banking")
        sys.exit()

    else:
        print("Invalid option.. please choose valid option")