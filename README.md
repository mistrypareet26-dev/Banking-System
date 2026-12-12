# Banking System

A command-line banking application built with Python and object-oriented programming. It supports account creation, deposits, withdrawals and transaction history, with data stored in JSON files.

## Features

- Create an account (a unique account number is generated automatically)
- Deposit money
- Withdraw money (rejects amounts larger than the balance)
- View the transaction history of an account
- Data saved in JSON files, so it persists between runs
- Custom exceptions for clear error handling

## Concepts Used

- Classes and objects
- Encapsulation (private balance)
- Static methods and class methods
- Custom exceptions
- File handling with JSON

## Project Structure

```
Banking System/
├── bank/
│   ├── __init__.py
│   ├── accounts.py       # Account class: create, get, deposit, withdraw
│   ├── transaction.py    # Transaction class: create and list transactions
│   ├── storage.py        # load_data and save_data for JSON files
│   └── exceptions.py     # Custom exceptions
├── CLI.py                # Command-line menu
├── .gitignore
└── README.md
```

The `data/` folder holding `accounts.json` and `transactions.json` is created automatically when the first account is saved.

## Requirements

- Python 3
- No external libraries

## How to Run

```
python CLI.py
```

Menu:

```
1. Create account  2. Deposit  3. Withdraw  4. Transactions  5. Exit
```

## Data Format

**accounts.json**: a list of account records.

```json
[
    {
        "account_number": "3f2a9c1e-5b7d-4e2a-9c1f-8a6b2d4e7f10",
        "holder_name": "Alex",
        "account_type": "SAVINGS",
        "balance": 500
    }
]
```

**transactions.json**: one record per account, with its transactions nested inside.

```json
[
    {
        "account_number": "3f2a9c1e-5b7d-4e2a-9c1f-8a6b2d4e7f10",
        "transactions": [
            {
                "transaction_id": "trxn_231f5172",
                "transaction_type": "DEPOSIT",
                "amount": 500,
                "transaction_time": "2026-12-10 10:30:00"
            }
        ]
    }
]
```

## Error Handling

| Exception | Raised when |
|---|---|
| `AccountNotFoundError` | The account number does not exist |
| `InvalidAmountError` | The amount is zero or negative |
| `InsufficientFundsError` | A withdrawal is larger than the balance |
| `TransactionsNotFoundError` | The account has no transactions |

## Author

**Pareet Mistry**
GitHub: 
mistrypareet26-dev