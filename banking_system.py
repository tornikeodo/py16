class MethodValidatorMeta(type):
    def __new__(mcs, name, bases, namespace):
        for attr_name, attr_value in namespace.items():
            if attr_name.startswith('__') and attr_name.endswith('__'):
                continue
            
            if callable(attr_value):
                if not attr_name.startswith('_'):
                    raise ValueError(f"Method '{attr_name}' must start with '_'")
        
        return super().__new__(mcs, name, bases, namespace)


class BankAccount:
    bank_name = "My Bank"
    __total_accounts = 0
    __next_account_number = 1
    
    @staticmethod
    def validate_amount(amount):
        return amount > 0
    
    @classmethod
    def get_total_accounts(cls):
        return cls.__total_accounts
    
    def __init__(self, owner, balance):
        if not self.validate_amount(balance):
            raise ValueError("Balance must be positive")
        
        self._owner = owner
        self.__balance = balance
        
        self.__account_number = f"AN{BankAccount.__next_account_number:04d}"
        BankAccount.__next_account_number += 1
        BankAccount.__total_accounts += 1
    
    def deposit(self, amount):
        if not self.validate_amount(amount):
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
    
    def withdraw(self, amount):
        if not self.validate_amount(amount):
            raise ValueError("Withdraw amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
    
    def check_balance(self):
        return self.__balance
    
    def get_account_number(self):
        return self.__account_number
    
    def change_owner(self, new_owner):
        self._owner = new_owner
    
    def __str__(self):
        return f"Account: {self.__account_number} | Owner: {self._owner}"


class ValidatedClass(metaclass=MethodValidatorMeta):
    def _valid_method(self):
        return "This method is valid"
    
    def _another_valid_method(self):
        return "This is also valid"


if __name__ == "__main__":
    account1 = BankAccount("Nino Beridze", 1000)
    account2 = BankAccount("Giorgi Bakradze", 500)
    
    print(account1)
    print(account2)
    
    account1.deposit(500)
    print(f"After deposit: {account1.check_balance()}")
    
    account1.withdraw(200)
    print(f"After withdraw: {account1.check_balance()}")
    
    account1.change_owner("Mikhail Saakashvili")
    print(account1)
    
    print(f"Total accounts: {BankAccount.get_total_accounts()}")
    
    print(f"Account number: {account2.get_account_number()}")
