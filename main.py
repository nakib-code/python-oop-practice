
from models.customer import Customer
from models.account import BankAccount
from models.bank import Bank


bank = Bank("ABC Bank")


customer1 = Customer(
    101,
    "Ahmed",
    "ahmed@gmail.com",
    "01712345678"
)

customer2 = Customer(
    102,
    "Rahim",
    "rahim@gmail.com",
    "01812345678"
)


account1 = BankAccount(
    1001,
    customer1,
    "Savings",
    5000
)

account2 = BankAccount(
    1002,
    customer2,
    "Current",
    10000
)


bank.create_account(account1)
bank.create_account(account2)


def main_menu():
    while True:
        print("\n================================")
        print(f"       {bank.bank_name.upper()}")
        print("       BANK MANAGEMENT SYSTEM")
        print("================================")
        print("1. Create Bank Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Account Balance")
        print("5. Update Customer Information")
        print("6. Search Bank Account")
        print("7. Display All Accounts")
        print("8. Total Accounts")
        print("9. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                customer_id = int(input("Enter Customer ID: "))
                name = input("Enter Customer Name: ")
                email = input("Enter Email: ")
                phone = input("Enter Phone: ")
                account_number = int(input("Enter Account Number: "))
                account_type = input("Enter Account Type (Savings/Current): ")

                customer = Customer(
                    customer_id,
                    name,
                    email,
                    phone
                )

                account = BankAccount(
                    account_number,
                    customer,
                    account_type
                )

                bank.create_account(account)

            except ValueError:
                print("Invalid input! Please enter correct information.")

        elif choice == "2":
            try:
                account_number = int(input("Enter Account Number: "))
                account = bank.find_account(account_number)

                if account:
                    amount = float(input("Enter Deposit Amount: "))
                    account.deposit(amount)
                else:
                    print("Account not found!")

            except ValueError:
                print("Please enter a valid amount or account number.")

        elif choice == "3":
            try:
                account_number = int(input("Enter Account Number: "))
                account = bank.find_account(account_number)

                if account:
                    amount = float(input("Enter Withdrawal Amount: "))
                    account.withdraw(amount)
                else:
                    print("Account not found!")

            except ValueError:
                print("Please enter a valid amount or account number.")

        elif choice == "4":
            try:
                account_number = int(input("Enter Account Number: "))
                account = bank.find_account(account_number)

                if account:
                    print(f"Current Balance: {account.balance} BDT")
                else:
                    print("Account not found!")

            except ValueError:
                print("Invalid account number!")

        elif choice == "5":
            try:
                account_number = int(input("Enter Account Number: "))
                account = bank.find_account(account_number)

                if account:
                    print("\n1. Update Name")
                    print("2. Update Email")
                    print("3. Update Phone")

                    update_choice = input("Enter your choice: ")

                    if update_choice == "1":
                        new_name = input("Enter New Name: ")

                        if new_name.strip():
                            account.customer.name = new_name
                            print("Name updated successfully!")
                        else:
                            print("Name cannot be empty!")

                    elif update_choice == "2":
                        new_email = input("Enter New Email: ")
                        account.customer.email = new_email

                    elif update_choice == "3":
                        new_phone = input("Enter New Phone: ")
                        account.customer.phone = new_phone

                    else:
                        print("Invalid choice!")

                else:
                    print("Account not found!")

            except ValueError:
                print("Invalid input!")

        elif choice == "6":
            try:
                account_number = int(input("Enter Account Number: "))
                account = bank.find_account(account_number)

                if account:
                    account.display_account_info()
                else:
                    print("Account not found!")

            except ValueError:
                print("Invalid account number!")

        elif choice == "7":
            bank.display_all_accounts()

        elif choice == "8":
            print(f"Total Bank Accounts: {bank.total_accounts}")

        # Exit
        elif choice == "9":
            print("Thank you for using ABC Bank!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
