def is_even(number):
    if not isinstance(number, int):
        raise ValueError("Введите целое число")

    return number % 2 == 0  #ошибка
