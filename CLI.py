from bank.accounts import Account
from bank.transaction import Transaction
from bank.exceptions import (
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError,
    TransactionsNotFoundError,
)


def create_account():
    name = input("Enter holder name: ").strip()
    account_type = input("Enter account type: ").strip()
    number = Account.create_account(name, account_type)
    print("Account created. Your account number is:", number)


def deposit():
    number = input("Enter account number: ").strip()
    amount = float(input("Enter amount: "))
    account = Account.get_account(number)
    account.deposit(amount)
    print("Deposit successful. New balance:", account.balance)


def withdraw():
    number = input("Enter account number: ").strip()
    amount = float(input("Enter amount: "))
    account = Account.get_account(number)
    account.withdraw(amount)
    print("Withdrawal successful. New balance:", account.balance)


def list_transactions():
    number = input("Enter account number: ").strip()
    transactions = Transaction.list_transaction(number)
    for t in transactions:
        print(t["transaction_time"], t["transaction_type"], t["amount"])


def main():
    while True:
        print("\n1. Create account  2. Deposit  3. Withdraw  4. Transactions  5. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                create_account()
            elif choice == "2":
                deposit()
            elif choice == "3":
                withdraw()
            elif choice == "4":
                list_transactions()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Enter a valid number.")
        except (AccountNotFoundError, InvalidAmountError,
                InsufficientFundsError, TransactionsNotFoundError) as e:
            print(e)


if __name__ == "__main__":
    main()