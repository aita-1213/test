import pytest
from money import Money


class TestMoney:
    # constructor()
    def test_constructorに関して_引数が数値の場合_amountが正しく設定されること(
        self,
    ):
        # Arrange, Act
        money = Money(100)

        # Assert
        assert money.amount == 100

    def test_constructorに関して_引数が負の数値の場合_例外が発生すること(self):
        with pytest.raises(ValueError):
            Money(-100)

    def test_constructorに関して_引数が0の場合_例外が発生すること(self):
        with pytest.raises(ValueError):
            Money(0)

    @pytest.mark.parametrize(
        "money",
        [
            (2.5),
            ("10"),
            (None),
            ("こんにちわ"),
            (True),
        ],
    )
    def test_init_int以外の型を渡した場合_TypeErrorになること(self, money):
        with pytest.raises(TypeError):
            Money(money)

    # add()
    def test_addに関して_引数が数値の場合_TypeErrorが発生すること(self):
        money = Money(100)

        with pytest.raises(TypeError):
            result = money.add(50)

    def test_addに関して_引数がMoneyのインスタンスの場合_戻り値がamountと引数を足した値になること(self):
        money = Money(100)
        another_money = Money(50)

        result = money.add(another_money)

        assert result.amount == 150
        assert money.amount == 100

    def test_addに関して_戻り値がMoneyインスタンスになること(self):
        money = Money(100)
        another_money = Money(50)

        result = money.add(another_money)

        assert isinstance(result, Money)

    # subtract()
    def test_subtractに関して_引数が数値の場合_TypeErrorが発生すること(self):
        money = Money(100)

        with pytest.raises(TypeError):
            money.subtract(30)

    def test_subtractに関して_引数がMoneyインスタンスの場合_戻り値がamountから引数を引いた値になること(self):
        money = Money(100)
        another_money = Money(30)

        result = money.subtract(another_money)

        assert result.amount == 70
        assert money.amount == 100

    def test_subtractに関して_戻り値がMoneyインスタンスになること(self):
        money = Money(100)
        another_money = Money(30)

        result = money.subtract(another_money)

        assert isinstance(result, Money)

    def test_subtractに関して_計算結果がマイナスの場合_ValueErrorになること(self):
        money = Money(100)
        another_money = Money(130)

        with pytest.raises(ValueError):
            money.subtract(another_money)

    # apply_tax()
    def test_apply_taxに関して_戻り値がamountにTAX_RATEを加えた値になること(self):
        money = Money(100)

        result = money.apply_tax()

        assert result.amount == 110

    def test_apply_taxに関して_戻り値がMoneyインスタンスであること(self):
        money = Money(100)

        result = money.apply_tax()

        assert isinstance(result, Money)

    def test_apply_taxに関して_小数点以下の端数が切り捨てられていること(self):
        money = Money(999)

        result = money.apply_tax()

        assert result.amount == 1098  # 999 * 1.1 = 1098.9 -> 切り捨てて1098