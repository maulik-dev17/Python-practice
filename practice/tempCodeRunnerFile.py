    def withdrawals(self, amount):
        if amount < 0 <= self.__balance:
            self.__balance -= amount
            print("Withdrawals succefull")
        else:
            print("Insufficient balance or invalid amount")