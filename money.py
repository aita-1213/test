import math


class Money:
    TAX_RATE = 0.1

    def __init__(self, amount):
        if amount <= 0:
            raise ValueError("amountは0より大きい値でなければなりません")

        if not isinstance(amount, int):
            raise TypeError("amountは整数でなければなりません")

        self.amount = amount

    def add(self, other):
        # 1. otherがMoneyインスタンスであること
        if not isinstance(other, Money):
            raise TypeError("otherはMoneyインスタンスでなければなりません")

        # 2. 戻り値がMoneyインスタンスであること
        return Money(self.amount + other.amount)

    def subtract(self, other):
        # 3. otherがMoneyインスタンスであること
        if not isinstance(other, Money):
            raise TypeError("otherはMoneyインスタンスでなければなりません")

        # 5. お釣りが0未満になる場合は例外が発生すること
        result = self.amount - other.amount
        if result < 0:
            raise ValueError("お釣りは0以上でなければなりません")

        # 4. 戻り値がMoneyインスタンスであること
        return Money(result)

    def apply_tax(self):
        # 6. 戻り値がMoneyインスタンスであること
        # 7. 小数点以下を切り捨てていること（切り捨てられていること）
        taxed_amount = self.amount * (1 + self.TAX_RATE)

        return Money(math.floor(taxed_amount))
