from datetime import datetime
import secrets
from .storage import load_data, save_data
from .exceptions import AccountNotFoundError, TransactionsNotFoundError

transactions_file = "transactions.json"
accounts_file = "accounts.json"


class Transaction:
    
    def __init__(self, transaction_type, amount):
        
        self.transaction_id = "trxn_" + secrets.token_hex(4)
        self.transaction_type = transaction_type
        self.amount = amount
        self.transaction_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        
    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "transaction_time": self.transaction_time,
        }
        
        
        
    @staticmethod
    def get_account(accounts, account_number):
        
        for account in accounts:
            if account["account_number"] == account_number:
                return account
                
        return None
        
    @staticmethod
    def get_transaction(transactions, account_number):
            
        for record in transactions:
            if record["account_number"] == account_number:
                return record
                
        return None
            
    
        
    @staticmethod
    def create_transaction(account_number, transaction_type, amount):
        transactions = load_data(transactions_file)
        accounts = load_data(accounts_file)
        
        if Transaction.get_account(accounts, account_number) is None:
            raise AccountNotFoundError("Account Not Found")
        
        transaction = Transaction(transaction_type, amount)
        transaction_record = transaction.to_dict()

        
        
        record = Transaction.get_transaction(transactions, account_number)
        
        if record is not None:
            record["transactions"].append(transaction_record)
            
        else:
            transactions.append(
                {
                    "account_number" : account_number,
                    "transactions" : [transaction_record]
                }
            )
        
        
        save_data(transactions_file, transactions)
        
        
    
    @staticmethod
    def list_transaction(account_number):
        transactions = load_data(transactions_file)
        accounts = load_data(accounts_file)
        
        if Transaction.get_account(accounts, account_number) is None:
            raise AccountNotFoundError("Account Not Found")
        
        
        for record in transactions:
            if record["account_number"] == account_number:
                return record["transactions"]
            
        raise TransactionsNotFoundError(f"No transactions found for account {account_number}")
                
            
            
        
        