from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, account_holder: str, initial_balance: float):
        self.account_holder = account_holder

        self.__balance = initial_balance


    def get_balance(self) -> float:
        return self.__balance


    def deposit(self, amount: float):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Please enter a valid deposit amount.")


    def _deduct_balance(self, amount: float) -> bool:
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    @abstractmethod
    def withdraw(self, amount: float):
        pass



class SavingsAccount(BankAccount):
    def __init__(self, account_holder: str, initial_balance: float, interest_rate: float = 0.05):
        super().__init__(account_holder, initial_balance)
        self.interest_rate = interest_rate


    def withdraw(self, amount: float):
        if self._deduct_balance(amount):
            print(f"[Savings] Withdrew ${amount}. Remaining balance: ${self.get_balance()}")
        else:
            print("[Savings] Insufficient funds or invalid amount.")

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)


class CurrentAccount(BankAccount):
    def __init__(self, account_holder: str, initial_balance: float, overdraft_limit: float = 5000):
        super().__init__(account_holder, initial_balance)
        self.overdraft_limit = overdraft_limit


    def withdraw(self, amount: float):
        available = self.get_balance() + self.overdraft_limit
        if 0 < amount <= available:
            self._BankAccount__balance = self.get_balance() - amount
            print(f"[Current] Withdrew ${amount}. Current balance: ${self.get_balance()}")
        else:
            print("[Current] Overdraft limit exceeded.")



if __name__ == "__main__":
    acc1 = SavingsAccount("Rakib", 10000, interest_rate=0.04)
    acc2 = CurrentAccount("Sadia", 3000, overdraft_limit=5000)

    print(f"Account Holder: {acc1.account_holder}, Balance: ${acc1.get_balance()}")
    acc1.deposit(2000)
    acc1.withdraw(4000)
    acc1.add_interest()

    print("-" * 40)

    print(f"Account Holder: {acc2.account_holder}, Balance: ${acc2.get_balance()}")
    acc2.withdraw(6000)  

    print("-" * 40)

    accounts = [acc1, acc2]
    for acc in accounts:
        acc.withdraw(1000)