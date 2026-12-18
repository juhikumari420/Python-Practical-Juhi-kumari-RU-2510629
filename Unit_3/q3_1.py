# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0      
    interest_rate = 5

    def __init__(self, acc_no):
        self._acc_no = acc_no     
        self.__balance = 0       
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amt):
        if amt <= 0:
            print("Invalid amount")
            return False
        self.__balance += amt
        self.history.append(f"Deposit {amt}")
        return True

    def withdraw(self, amt):
        if amt <= 0 or amt > self.__balance:
            print("Invalid amount or low balance")
            return False
        self.__balance -= amt
        self.history.append(f"Withdraw {amt}")
        return True

    def transfer(self, other, amt):
        if self.withdraw(amt):
            other.deposit(amt)

    def show(self):
        print("Balance:", self.__balance, "History:", self.history)
        print("Total accounts:", BankAccount.total_accounts, "Rate:", BankAccount.interest_rate)

    @classmethod
    def set_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def valid(acc_no):
        return acc_no.isdecimal()

accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Rate 7.Exit")
    ch = input("Choice: ")

    try:
        if ch == "7":
            break
        elif ch == "6":
            BankAccount.set_rate(float(input("New rate: ")))
            print("Rate:", BankAccount.interest_rate)
        elif ch in ["1", "2", "3", "4", "5"]:
            no = input("Account no: ")
            if ch == "1":
                if BankAccount.valid(no) and no not in accounts:
                    accounts[no] = BankAccount(no)
                    print("Account created")
                else:
                    print("Invalid or already exists")
            elif no not in accounts:
                print("Account not found")
            elif ch == "2":
                accounts[no].deposit(float(input("Amount: ")))
            elif ch == "3":
                accounts[no].withdraw(float(input("Amount: ")))
            elif ch == "4":
                to = input("To account no: ")
                if to in accounts and to != no:
                    accounts[no].transfer(accounts[to], float(input("Amount: ")))
                else:
                    print("Invalid receiver")
            elif ch == "5":
                accounts[no].show()
        else:
            print("Invalid choice")
    except ValueError:
        print("Enter a valid number")