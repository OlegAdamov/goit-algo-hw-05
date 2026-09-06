# Генерування номерів
from typing import Callable, Generator
import re

def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    функція generator_numbers аналізує текст, ідентифікувє всі дійсні числа, що вважаються частинами доходів,
    і повертає їх як генератор.
    """
    # Регулярний вираз знаходить числа
    regexp = r" (\d*\.+\d*) "

    for num in re.finditer(regexp, text):   # шукаємо збіги по черзі, не завантажуючи всі результати в пам'ять одночасно
        num = float(num.group())    # витягуємо з об'єкта Match та перетворюємо знайдені значення на дійсні числа
        yield num   # перетворюємо функцію на генератор, що дозволяє економно обробляти навіть величезні тексти


def sum_profit(text: str, func: Callable[[str], float]) -> float:
    """
    функцію sum_profit використовувє generator_numbers для підсумовування цих чисел і обчислення загального прибутку.
    """
    sum_of_total = 0
    for amount in func(text):   # Ітерація по значеннях генератора
        sum_of_total += amount

    return sum_of_total   # Повертаємо загальний дохід 


def main():
    text = """Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід,
    доповнений додатковими надходженнями 27.45 і 324.00 доларів."""

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")       # Загальний дохід: 1351.46


if __name__ == '__main__':
    main()