# Python Banking System

A simple command-line banking application built with Python. It allows users to create bank accounts, deposit money, withdraw money, check balances, and view transaction history.

## Features
- Create Savings and Current accounts
- Deposit money
- Withdraw money
- Check account balances
- View transaction history
- Save and load account records using JSON
- Validate user input
- Support overdrafts for Current Accounts

## Object-Oriented Programming Concepts

- **Encapsulation:** Account balance is protected using a private attribute.
- **Inheritance:** SavingsAccount and CurrentAccount inherit from BankAccount.
- **Polymorphism:** Each account type has its own withdrawal implementation.
- **Abstraction:** BankAccount defines a common structure for bank accounts.

## Project Structure

```text
Python-Banking-System/
├── main.py
├── accounts.py
├── bank.py
├── transactions.json
├── README.md
└── requirements.txt
```

## Requirements
- Python 3.10 or later
- No third-party packages required.

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

```bash
python main.py
```

## Storage
Account information and transaction history are stored locally in `transactions.json`.

## Author
Developed as part of my Python internship training.