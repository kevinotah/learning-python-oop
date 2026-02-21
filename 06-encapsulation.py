# Encapsulation - hiding all the data and functionalities of a class within itself in order to control access or usage

# example of a class without Encapsulation
class BadBankAccount:
    def __init__(self, balance):
        self.balance = balance # not protected
        
account1 = BadBankAccount(0.0)
account1.balance = -999 # users should not be able to do this
print(f"{account1.balance}\n") 

# example of a class with Encapsulation 
class BankAccount:
    def __init__(self):
        self._balance = 0.0 # protected
        
    @property # getter property
    def balance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount < 1:
            raise ValueError("Deposit amount must be at least $1.")
        self._balance += amount
        
    def withdraw(self, amount):
        if amount < 1:
            raise ValueError("Withdrawal amount must be at least $1.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount
        
account2 = BankAccount()
print(f"{account2.balance}\n")
# account2.balance = -999 won't work because a setter wasn't created, forcing users to use the deposit and withdraw methods, thereby controlling access.
account2.deposit(200)
print(f"{account2.balance}\n")

account2.withdraw(50)
print(f"{account2.balance}\n")


# current P-OOP video timestamp: 1:55:10