
import json
from accounts import SavingsAccount, CurrentAccount


class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}
        self.load_accounts()

    def add_account(self, account):
        account_number = account.account_number

        if account_number in self.accounts:
            raise ValueError("Account number already exists!")

        self.accounts[account_number] = account
        self.save_accounts()

        print("Account created successfully!")

    def get_account(self, account_number):
        account = self.accounts.get(account_number)

        if account is None:
            raise ValueError("Account not found!")

        return account

    def view_accounts(self):
        if not self.accounts:
            print("No accounts available.")
            return

        print(f"\n===== {self.bank_name} ACCOUNTS =====")

        for account_number, account in self.accounts.items():
            print(f"Account Number: {account_number}")
            print(f"Account Owner: {account.owner}")
            print(f"Account Type: {type(account).__name__}")
            print(f"Balance: ₦{account.balance:,.2f}")
            print("-" * 30)

    def view_transactions(self, account_number):
        account = self.get_account(account_number)

        if not account.transactions:
            print("No transactions found.")
            return

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in account.transactions:
            print(f"Type: {transaction['type']}")
            print(f"Amount: ₦{transaction['amount']:,.2f}")
            print(f"Balance: ₦{transaction['balance']:,.2f}")
            print("-" * 25)

    def save_accounts(self):
        data = {}

        for number, account in self.accounts.items():
            data[number] = {
                "owner": account.owner,
                "balance": account.balance,
                "type": type(account).__name__,
                "transactions": account.transactions
            }

            if isinstance(account, CurrentAccount):
                data[number]["overdraft_limit"] = account.overdraft_limit

        with open("transactions.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_accounts(self):
        try:
            with open("transactions.json", "r") as file:
                data = json.load(file)

            for number, details in data.items():

                if details["type"] == "SavingsAccount":
                    account = SavingsAccount(
                        number,
                        details["owner"],
                        details["balance"]
                    )

                elif details["type"] == "CurrentAccount":
                    account = CurrentAccount(
                        number,
                        details["owner"],
                        details["balance"],
                        details.get("overdraft_limit", 50000)
                    )

                else:
                    continue

                account.transactions = details.get("transactions", [])
                self.accounts[number] = account

        except FileNotFoundError:
            self.accounts = {}