from decorators import is_positive


@is_positive
def get_balance(income, expense):
    """Обчислює різницю між доходом та витратами."""
    return income - expense


if __name__ == "__main__":
    print(get_balance(500, 200))   # 300 більший за 0 -> поверне True
    print(get_balance(100, 400))   # -300 менший за 0 -> поверне False
    print(get_balance(250, 250))   # 0 не більший за 0 -> поверне False