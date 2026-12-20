

class BankAccount:

    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, name, balance=0):

        if not self.validate_account(account_no):
            raise ValueError("Invalid account number")

        self._account_no = account_no
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return str(number).isdigit() and 6 <= len(str(number)) <= 12

    @classmethod
    def update_interest(cls, rate):
        if rate < 0:
            raise ValueError("Invalid rate")
        cls.interest_rate = rate

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Invalid amount")

        self.__balance += amount
        self.history.append("Deposited: " + str(amount))

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Invalid amount")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        self.history.append("Withdrawn: " + str(amount))

    def transfer(self, other, amount):

        self.withdraw(amount)
        other.deposit(amount)

        self.history.append("Transfer completed")

    def show_balance(self):
        return self.__balance


accounts = {}

while True:

    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest")
    print("0. Exit")

    choice = input("Enter choice: ")

    try:

        if choice == "0":
            break

        elif choice == "1":

            number = input("Account Number: ")

            if number in accounts:
                raise ValueError("Account already exists")

            name = input("Name: ")
            balance = float(input("Opening Balance: "))

            accounts[number] = BankAccount(number, name, balance)
            print("Account Created")

        elif choice in ["2", "3", "4", "5", "6"]:

            number = input("Account Number: ")

            if number not in accounts:
                raise ValueError("Account not found")

            account = accounts[number]

            if choice == "2":
                account.deposit(float(input("Amount: ")))

            elif choice == "3":
                account.withdraw(float(input("Amount: ")))

            elif choice == "4":

                target = input("Receiver Account: ")

                if target not in accounts:
                    raise ValueError("Receiver not found")

                amount = float(input("Amount: "))
                account.transfer(accounts[target], amount)

            elif choice == "5":
                print("Balance:", account.show_balance())

            elif choice == "6":
                print(account.history)

        elif choice == "7":

            rate = float(input("New Interest Rate: "))
            BankAccount.update_interest(rate)

        else:
            print("Invalid choice")

    except ValueError as e:
        print("Error:", e)

print("Total Accounts:", BankAccount.total_accounts)