class Calculator:
    def __init__(self):
        # 必要に応じて初期化処理（今回はシンプルにするため空）
        pass

    def add(self, a, b):
        return a + b

    def is_even(self, n):
        return n % 2 == 0

    def get_greeting(self, name):
        return f"Hello, {name}!"

    def get_user_age(self, user_dict):
        return user_dict.get("age", 0)

    # 【バグあり】掛け算の関数（実は足し算になっている）
    def multiply(self, a, b):
        return a * b

    # 【バグあり】年齢確認（18歳「以上」が成人だが...）
    def is_adult(self, age):
        return age >= 18

    def divide(self, a, b):
        return a / b