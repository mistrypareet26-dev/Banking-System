from .storage import load_data, save_data
from .exceptions import AccountNotFoundError, InsufficientFundsError, InvalidAmountError
from .transaction import Transaction
import uuid

accounts_file = "accounts.json"

class Account:
    
    def __init__(self, account_number, holder_name, account_type, balance=0):
        self.account_number = account_number
        self.account_type = account_type
        self.holder_name = holder_name
        self.__balance = balance
        
    @property
    def balance(self):
        return self.__balance
    
    
    def to_dict(self):
        return {
            "account_number" : self.account_number,
            "holder_name" : self.holder_name,
            "account_type" : self.account_type,
            "balance" : self.__balance
        }
        
    @classmethod
    def from_dict(cls, data):
        return cls(data["account_number"], data["holder_name"],
                   data["account_type"], data["balance"])
    
    
    @staticmethod
    def create_account(holder_name, account_type):
        accounts = load_data(accounts_file)
        
        account_number = str(uuid.uuid4())
               
        account = Account(account_number, holder_name, account_type, 0)
        
        record = account.to_dict()
        
        accounts.append(record)
        
        save_data(accounts_file, accounts)
        
        return account_number
    
     
    @staticmethod
    def get_account(account_number):
        accounts = load_data(accounts_file)

        for record in accounts:
            if record["account_number"] == account_number:
                return Account.from_dict(record)

        raise AccountNotFoundError("Account Not Found")
    
    
    
    def deposit(self, amount):
        accounts = load_data(accounts_file)
        
        
        if amount <= 0:
            raise InvalidAmountError("Amount entered is INVALID")
        
        self.__balance += amount
        
        for record in accounts:
            if record["account_number"] == self.account_number:
                record["balance"] = self.__balance
        
        save_data(accounts_file, accounts)
        
        Transaction.create_transaction(self.account_number, "DEPOSIT", amount)
        
        
        
    def withdraw(self, amount):
        accounts = load_data(accounts_file)
        
        if amount <= 0:
            raise InvalidAmountError("Amount entered is INVALID")
        
        if amount > self.__balance:
            raise InsufficientFundsError("Insufficient Balance")
        
        self.__balance -= amount
        
        for record in accounts:
            if record["account_number"] == self.account_number:
                record["balance"] = self.__balance
                
        save_data(accounts_file, accounts)
        
        Transaction.create_transaction(self.account_number, "WITHDRAW", amount)
        
        

        
         