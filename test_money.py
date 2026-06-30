import pytest
from money import Money

class test_Money:
    #constructor()
    def test_constructorに関して_引数を受け取った場合_amountが正しく設定されること(self):
        money = Money(100)
        assert money.amount == 100

    def test_constructorに関して_引数が負の値の場合_エラーが発生すること(self):
        with pytest.raises(TypeError):
            Money(-50)

    def test_constructorに関して_引数が0の場合_エラーが発生すること(self):
        with pytest.raises(ValueError):
            Money(0)

    #add()
    def test_addに関して_引数が数値の場合_戻り値がamountと引数を加算した値になること(self):
        money = Money(100)
        result = money.add(50)
        assert result == 150


    #subtract()
    def test_subtractに関して_引数が数値の場合_戻り値がamountから引数を減算した値になること(self):
        money = Money(100)
        result = money.subtract(30)
        assert result == 70
    
    def test_subtractに関して_おつりが負の値になる場合_エラーが発生すること(self):
        money = Money(100)
        with pytest.raises(ValueError):
            money.subtract(150)


    #subtract()
    def test_apply_taxに関して_税率が正しく適用されること(self):
        money = Money(100)
        result = money.apply_tax()
        assert result == 110