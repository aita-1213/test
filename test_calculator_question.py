# test_main.py
import pytest
from calculator import Calculator  # クラスをインポート


class TestCalculatorQuestion:

    # ==========================================
    # 準備：フィクスチャ（Fixture）の設定
    # ==========================================
    # 各テスト関数が始まる前に、自動で Calculator のインスタンス（道具）を準備してくれる仕組みです。
    # 下のテスト関数の引数に「calculator」と書くだけで、このインスタンスが使えます。
    # ※クラス内のメソッドなので、先頭に self を付けます。
    @pytest.fixture
    def calculator(self):
        return Calculator()

    # ==========================================
    # 基礎編：インスタンスのメソッドをテストしよう
    # ==========================================

    # 課題1: addメソッドを使って、1 + 2 が 3 になることをテストしてください。
    def test_add_1と2を渡した場合_3になること(self, calculator):
        # TODO: ここに assert calculator.add(...) を書く
        assert calculator.add(1 , 2) == 3

    # 課題2: addメソッドを使って、マイナスの計算（-1 + 1 が 0 になること）をテストしてください。
    def test_add_マイナス1と1を渡した場合_0になること(self, calculator):
        # TODO: ここに assert calculator.add(...) を書く
        assert calculator.add(-1 , 1) == 0

    # 課題3: is_evenメソッドに 4 を渡したら True が返ることをテストしてください。
    def test_is_even_4を渡した場合_Trueになること(self, calculator):
        # TODO: ここに assert calculator.is_even(...) を書く
        assert calculator.is_even(4) == True

    # 課題4: is_evenメソッドに 5 を渡したら False が返ることをテストしてください。
    def test_is_even_5を渡した場合_Falseになること(self, calculator):
        # TODO: ここに assert calculator.is_even(...) を書く
        assert calculator.is_even(5) == False

    # 課題5: get_greetingメソッドに "Python" を渡したら "Hello, Python!" になるかテストしてください。
    def test_get_greeting_Pythonを渡した場合_HelloPythonになること(self, calculator):
        # TODO: ここに assert calculator.get_greeting(...) を書く
        assert calculator.get_greeting("Python") == "Hello, Python!"

    # 課題6: get_user_ageメソッドに {"name": "Alice", "age": 20} を渡し、20 が返るかテストしてください。
    def test_get_user_age_年齢20の辞書を渡した場合_20になること(self, calculator):
        # TODO: 辞書を作って calculator.get_user_age(...) の結果を assert する
        assert calculator.get_user_age({"name": "Alice", "age": 20}) == 20

    # ==========================================
    # 実践編：テストでバグを見つけて修正しよう
    # ==========================================

    # 課題7: multiplyメソッドで 3 * 4 が 12 になるかテストしてください。
    # ※実行するとエラー（F）になるはずです！確認したら main.py の multiply メソッドを修正して成功（.）させてください。
    def test_multiply_3と4を渡した場合_12になること(self, calculator):
        # TODO: ここに assert calculator.multiply(...) を書く
        assert calculator.multiply(3, 4) == 12

    # 課題8: is_adultメソッドは18歳「以上」でTrueになるべきです。18 を渡して True になるかテストしてください。
    # ※これもエラーになります。境界値のバグです。main.py の不具合（不等号）を直しましょう。
    def test_is_adult_18を渡した場合_Trueになること(self, calculator):
        # TODO: ここに assert calculator.is_adult(...) を書く
        assert calculator.is_adult(18) == True

    # ==========================================
    # 応用編：pytestの便利な機能を知ろう
    # ==========================================

    # 課題9: divideメソッドで 10 を 0 で割ると ZeroDivisionError が起きることをテストします。
    # 引数の calculator を忘れずに使いましょう。
    def test_divide_0で割った場合_ZeroDivisionErrorになること(self, calculator):
        # TODO: with pytest.raises(ZeroDivisionError): の下に適切な処理を書く
        with pytest.raises(ZeroDivisionError):
            calculator.divide(10, 0)

    # 課題10: 複数のデータを一気にテストする @pytest.mark.parametrize を使ってみましょう。
    # 以下のコメントアウト（括弧とクォーテーション）を外して実行し、3パターンの計算が一度にテストされることを確認してください。
    # ※引数の最後に「calculator」を入れるのがルールです（self の後、parametrize の引数の後ろ）。
    
    @pytest.mark.parametrize("a, b, expected", [
        (2, 3, 5),
        (10, 20, 30),
        (-5, 5, 0)
    ])
    def test_add_複数パターンを渡した場合_期待値になること(self, a, b, expected, calculator):
        assert calculator.add(a, b) == expected
    