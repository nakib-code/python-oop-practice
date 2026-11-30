
class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.__accounts = []

    # Create Bank Account
    def create_account(self, account):
        for existing_account in self.__accounts:
            if existing_account.account_number == account.account_number:
                print("Account number already exists!")
                return

        self.__accounts.append(account)
        print("Bank account created successfully!")

    # Find Account
    def find_account(self, account_number):
        for account in self.__accounts:
            if account.account_number == account_number:
                return account

        return None

    # Display All Accounts
    def display_all_accounts(self):
        if not self.__accounts:
            print("No accounts found!")
            return

        print(f"\n========== {self.bank_name} ==========")

        for account in self.__accounts:
            account.display_account_info()

    # Getter for Total Accounts
    @property
    def total_accounts(self):
        return len(self.__accounts)
