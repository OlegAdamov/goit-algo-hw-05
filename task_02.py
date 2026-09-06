# Генерування номерів
from typing import Callable
import re

def generator_numbers(text: str):
    """
    функція generator_numbers аналізує текст, ідентифікувє всі дійсні числа, що вважаються частинами доходів,
    і повертає їх як генератор.
    """
    regexp = r"^ \d*\.+\d*$ "
    number_list = text.re
    pass


def sum_profit(text: str, func: Callable):
    """
    функцію sum_profit використовувє generator_numbers для підсумовування цих чисел і обчислення загального прибутку.
    """

    pass


def main():
    text = """Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід,
    доповнений додатковими надходженнями 27.45 і 324.00 доларів."""

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")       # Загальний дохід: 1351.46


if __name__ == '__main__':
    main()