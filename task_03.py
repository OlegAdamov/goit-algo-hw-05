import sys
from pathlib import Path
from collections import Counter
from typing import Generator, Callable


# скрипт для аналізу файлів логів.
def parse_log_line(line: str) -> dict:  # Функція для парсингу рядків логу.)

    log_list = []
    with open(line, 'r') as file:   # ПЕРЕРОБИТИ, Зробити за допомогою "yield"
        # ~\python_core_2-0\m_05_functional_programming_and_embedded_modules_python\return_generator.py 
        
        
        
        for line in file:
            line_list = line.split(' ')
            log_dict = {}
            log_dict['date'] = line_list[0]
            log_dict['time'] = line_list[1]
            log_dict['status'] = line_list[2]
            log_dict['message'] = ' '.join(line_list[3:]).strip()
            log_list.append(log_dict)

    return log_list


def load_logs(file_path: str) -> list: # Функція для завантаження логів з файлу.
    pass


def filter_logs_by_level(logs: list, level: str) -> list: # Функція для фільтрації логів за рівнем.
    pass


def count_logs_by_level(logs: list) -> dict: # Функція для підрахунку записів за рівнем логування.
    pass

# Результати мають бути представлені у вигляді таблиці з кількістю записів для кожного рівня.
def display_log_counts(counts: dict): # Функція форматує та виводить результати.
    # data = count_logs_by_level().
    pass







def main():

    if len(sys.argv) < 2:
        user_input = 'logfile.log'
    else:
        user_input = sys.argv[1].lower()
    if len(sys.argv) == 3:
        status = sys.argv[2].lower()
    else:
        status = None
    path_name = Path(user_input)
    file_name = None
    # print(path_name, type(path_name), status, type(status))
    print(parse_log_line(path_name))


if __name__ == '__main__':
    main()
