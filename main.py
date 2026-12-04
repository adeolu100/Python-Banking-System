
from accounts import SavingsAccount, CurrentAccount
from bank import Bank


my_bank = Bank("Faith Bank")


def create_account():
    print("\n===== CREATE ACCOUNT =====")

    account_number = input("Enter account number: ").strip()
    owner = input("Enter account owner's name: ").strip()

    if not account_number or not owner:
        print("Account number and name cannot be empty!")
        return

    try:
        account_type = input(
            "Choose account type (1. Savings, 2. Current): "
        )

        balance = float(input("Enter opening balance: "))

        if balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        if account_type == "1":
            account = SavingsAccount(
                account_number, owner, balance
            )

        elif account_type == "2":
            account = CurrentAccount(
                account_number, owner, balance
            )

        else:
            print("Invalid account type!")
            return

        my_bank.add_account(account)

    except ValueError as error:
        print("Error:", error)


def deposit_money():
    try:
        number = input("Enter account number: ")
        account = my_bank.get_account(number)

        amount = float(input("Enter deposit amount: "))

        account.deposit(amount)
        my_bank.save_accounts()

    except ValueError as error:
        print("Error:", error)


def withdraw_money():
    try:
        number = input("Enter account number: ")
        account = my_bank.get_account(number)

        amount = float(input("Enter withdrawal amount: "))

        account.withdraw(amount)
        my_bank.save_accounts()

    except ValueError as error:
        print("Error:", error)


def check_balance():
    try:
        number = input("Enter account number: ")
        account = my_bank.get_account(number)

        print(f"Account Owner: {account.owner}")
        print(f"Balance: ₦{account.balance:,.2f}")

    except ValueError as error:
        print("Error:", error)


def main():
    while True:
        print("\n===== FAITH BANK =====")
        print("1. Create Account")
        print("2. View All Accounts")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Balance")
        print("6. Transaction History")
        print("7. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            create_account()

        elif choice == "2":
            my_bank.view_accounts()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            withdraw_money()

        elif choice == "5":
            check_balance()

        elif choice == "6":
            try:
                number = input("Enter account number: ")
                my_bank.view_transactions(number)

            except ValueError as error:
                print("Error:", error)

        elif choice == "7":
            print("Thank you for banking with Faith Bank!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
