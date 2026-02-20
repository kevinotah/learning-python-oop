# Static Methods
# Methods that belong to the class and consequentially to all the objects/instances of that class

class BankAccount:
    MIN_BALANCE = 100
    
    def __init__(self, owner, balance = 0): # dunder method (starts and ends with two underscores)
        self.owner = owner
        self._balance = balance
                    
    def _is_valid_amount(self, amount): # protected method (starts with one underscore)
        return amount > 1
    
    def __log_transaction(self, transaction_type, amount): # private method (starts with two underscores)
        print(f"Logging {transaction_type} of ${amount}. New balance: ${self._balance}\n")
        
    def deposit(self, amount, transaction_type): # Instance method
        if self._is_valid_amount(amount):
            self._balance += amount
            self.__log_transaction(transaction_type, amount)
        else:
            print("Deposit amount must be at least $1\n")
        
            
    @staticmethod # decorator to create static methods
    def is_valid_interest_rate(rate): # Static method
        return 0 <= rate <= 5
    
        
account1 = BankAccount("Youens", 500)
account1.deposit(200, "deposit")

print(BankAccount.is_valid_interest_rate(4)) # standard practice
print(account1.is_valid_interest_rate(3)) 

# account1.__log_transaction("transfer receipt", 50) won't work because private methods can't be accessed outside the class
