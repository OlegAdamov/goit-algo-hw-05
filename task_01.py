# Ряд Фібоначчі

def caching_fibonacci():
    """
     функція caching_fibonacci, створює та використовує кеш для зберігання і повторного
    використання вже обчислених значень чисел Фібоначчі.    
    """
    cache = {}

    def fibonacci(n):
        if n <= 0: return 0 # Якщо приймаємо нуль або від'ємне значення, повертаємо 0
        if n == 1: return 1 # Якщо приймаємо 1 повертаємо 1
        if n in cache:  # Якщо число вже знаходиться у кеші
            return cache[n] # Функція повертає значення з кешу
        else:   # Якщо число не знаходиться у кеші
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)  # Обчислюємо результат та зберігаємо у кеші
            return cache[n] # Повертаємо обчислений результат
        
    return fibonacci    # повертаємо внутрішню функцію fibonacci(n)


def main():
    # Отримуємо функцію fibonacci
    fib = caching_fibonacci()

    # Використовуємо функцію fibonacci для обчислення чисел Фібоначчі
    print(fib(10))  # Виведе 55
    print(fib(15))  # Виведе 610
    print(fib(5))
    print(fib(0))
    print(fib(1))
    print(fib(-1))


if __name__ == '__main__':
    main()