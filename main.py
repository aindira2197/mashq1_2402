class BankAccount:
    def __init__(self, owner, balance, currency):
        self.__owner = owner
        self.__balance = balance
        self.__currency = currency

    @property
    def owner(self):
        return self.__owner

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value > 0:
            self.__balance = value
        else:
            print("Xatolik")

    @property
    def currency(self):
        return self.__currency

    @currency.setter
    def currency(self, value):
        if value == "UZS" or value == "USD" or value == "EUR":
            self.__currency = value
        else:
            self.__currency = "UZS"

    def info(self):
        print(f"Owner: {self.owner} Balance: {self.balance} currency: {self.currency}")


o1 = BankAccount("Tom", 1290, "EUR")
o1.info()

o1.balance = -12
o1.currency = "RBL"

o1.info()
