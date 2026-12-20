
from datetime import datetime
class BankAccount:
    total_accounts = 0        
    interest_rate = 4.0       
    MIN_BALANCE = 500           
    def __init__(self, acc_no, holder, balance=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be exactly 10 digits")
        self._acc_no = acc_no             
        self.holder = holder
        self.__balance = float(balance)    
        self._history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", balance)
    @property
    def balance(self):
        return self.__balance
    @property
    def acc_no(self):
        return self._acc_no
    def _log(self, kind, amount):
        self._history.append((datetime.now().strftime("%Y-%m-%d %H:%M:%S"), kind, amount, self.__balance))
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: minimum balance Rs.{BankAccount.MIN_BALANCE} must remain")
        self.__balance -= amount
        self._log("WITHDRAW", amount)
    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self._history[-1] = (self._history[-1][0], f"TRANSFER->{other.acc_no}", amount, self.__balance)
    def show_history(self):
        for t, kind, amt, bal in self._history:
            print(f"  {t} | {kind:<22} | {amt:>10.2f} | Balance {bal:>10.2f}")
    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate
    @staticmethod
    def validate_account_number(acc_no):
        return isinstance(acc_no, str) and acc_no.isdigit() and len(acc_no) == 10
    def __str__(self):
        return f"[{self._acc_no}] {self.holder:<12} Balance: Rs.{self.__balance:,.2f}"
accounts = {}
def find(prompt):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError("Account not found")
    return accounts[no]
def main():
    menu = """
1.Create account  2.Deposit  3.Withdraw  4.Transfer
5.Show account    6.History  7.Set interest rate  8.Bank summary  0.Exit"""
    while True:
        print(menu)
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                no, name = input("Account no (10 digits): "), input("Holder name: ")
                accounts[no] = BankAccount(no, name, float(input("Opening balance: ")))
                print("  Account created.")
            elif ch == "2":
                find("Account no: ").deposit(float(input("Amount: ")))
                print("  Deposited.")
            elif ch == "3":
                find("Account no: ").withdraw(float(input("Amount: ")))
                print("  Withdrawn.")
            elif ch == "4":
                src, dst = find("From account: "), find("To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print("  Transfer successful.")
            elif ch == "5":
                print(find("Account no: "))
            elif ch == "6":
                find("Account no: ").show_history()
            elif ch == "7":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "8":
                print(f"Total accounts: {BankAccount.total_accounts}, interest rate: {BankAccount.interest_rate}%")
                for a in accounts.values():
                    print(" ", a)
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print("  Error:", e.args[0] if e.args else e)
if __name__ == "__main__":
    main()
