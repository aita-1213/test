class Money:
    TAX_RATE = 0.1

    def __init__(self, amount):
        if amount <= 0:
            raise ValueError("amountは0より大きい値でなければなりません。")

        #amountが整数であること

        self.amount = amount

    def add(self, other):
        #otherがMoneyインスタンスであること
        #戻り値がMoneyインスタンスであること
        return self.amount + other

    def subtract(self, other):
        #otherがMoneyインスタンスであること
        #戻り値がMoneyインスタンスであること
        #おつりが負の値になる場合はエラーを返すこと
        if self.amount - other < 0:
            raise ValueError("おつりは正の値でなければなりません。")
        return self.amount - other

    def apply_tax(self):
        #戻り値がMoneyインスタンスであること
        #小数点は切り捨ててあること
        taxed_amount = self.amount * (1 + self.TAX_RATE)

        return taxed_amount