# DAY - 11 - Bank Process using Inheritance and Encapsulation , METHOD OVERRIDING

# Create a parent class BankAccount
# Declare accountNumber and balance as privates
# Create getter and setter methods(Encapsulation)
# Add methods deposit() and withdraw()
# Create a child class SavingsAccount that inherits BankAccount
# Add a new variable interestRate to SavingsAccount
# Create a method calculateInterest() to calculate interest
# In the main() method:
# ---> Create a SavingsAccount object
# ---> Set the account number and balance
# ---> Deposit 2000
# ---> Withdraw 500
# ---> Calculate and display the interest


class BankAccount:

    def __init__(self):
        self.__acc = 0
        self.__balance = 0

    def get_accountNumber(self):
        return self.__acc

    def get_balance(self):
        return self.__balance

    def set_accountNumber(self, acc):
        self.__acc = acc

    def set_balance(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited Amount:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn Amount:", amount)
        else:
            print("Insufficient Balance")


class SavingsAccount(BankAccount):

    def __init__(self, interestRate):
        self.interestRate = interestRate

    def calculateInterest(self):
        interest = self.get_balance() * self.interestRate / 100
        return interest
    
def main():

    account1 = SavingsAccount(5)

    account1.set_accountNumber(1234567)
    print("\nAccount Number:", account1.get_accountNumber())

    account1.set_balance(150000)
    print("Balance:", account1.get_balance())
    print()

    account1.deposit(2000)
    print("Balance:", account1.get_balance())
    print()

    account1.withdraw(500)
    print("Balance:", account1.get_balance())
    print()

    print("Interest:", account1.calculateInterest())

main()


# Method overriding

class Parent:
    
    def mobile(self):
        return "Calls"

class Child(Parent):

    def mobile(self):
        return "Games"

p1 = Parent()
c1 = Child()

print("Parent class:",p1.mobile())
print("Child class:",c1.mobile())