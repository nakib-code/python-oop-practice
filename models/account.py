
class BankAccount:
    def __init__(self, account_number, customer, account_type, balance=0):
        self.account_number = account_number  
        self.customer = customer
        self._account_type = account_type     
        self.__balance = balance              

    # Getter for Balance
    @property
    def balance(self):
        return self.__balance

    # Deposit Method
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero!")
            return

        self.__balance += amount
        print(f"Successfully deposited: {amount} BDT")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        print(f"Successfully withdrawn: {amount} BDT")

    # Display Account Information
    def display_account_info(self):
        print("\n========== ACCOUNT INFORMATION ==========")
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.customer.name}")
        print(f"Account Type: {self._account_type}")
        print(f"Current Balance: {self.__balance} BDT")
        print("=========================================")
