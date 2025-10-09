class BankAccount:
    """A bank Account"""

    def __init__(self, client: str, balance: float = 0):
        self.client = client
        self.__balance = balance

    def deposit(self, Amount : float) -> None:
        self.__balance += Amount

    def WithDraw(self, Amount: float) -> None:
        
        if Amount <= self.__balance:
            self.__balance -= Amount
        else:
            print("Ensufficient Balance: 0")


    def get_balance(self) -> None:
        return self.__balance


acc = BankAccount("Ali", 1000)
acc.WithDraw(300)
acc.deposit(500)
print(acc.get_balance())