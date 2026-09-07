import sys
from pathlib import Path
from collections import Counter
from typing import Generator, Callable

# скрипт для аналізу файлів логів.

# Функція для парсингу рядків лог файлу.
def parse_log_line(line: str) -> dict:  

    line_list = line.split(' ')
    log_dict = {}
    log_dict['date'] = line_list[0]
    log_dict['time'] = line_list[1]
    log_dict['level'] = line_list[2]
    log_dict['message'] = ' '.join(line_list[3:]).strip()

    return log_dict


# Функція для завантаження логів з файлу.
def load_logs(file_path: str) -> list:

    log_list = []
    with open(file_path, 'r') as file:

        try:
            for line in file:
                log_list.append(parse_log_line(line))
        except Exception as e:
            return e
        
    return log_list


# Функція для фільтрації логів за рівнем.
def filter_logs_by_level(logs: list, level: str) -> list:
    filter_list = list(filter(lambda log_dict: log_dict['level'].lower() == level, logs))

    return filter_list


# Функція для підрахунку записів за рівнем логування.
def count_logs_by_level(logs: list) -> dict:

    count_list = map(lambda log: log['level'], logs)
    count_dict = dict(Counter(count_list))
    # print(f"Def counter logs: {count_dict = }")

    return count_dict

# Результати мають бути представлені у вигляді таблиці з кількістю записів для кожного рівня.
def display_log_counts(counts: dict): # Функція форматує та виводить результати.
    # print(f"Def display: {counts = }")
    header = f"{'Logging level':<15} | {'Quantity':<10}" # Рівень логування | Кількість
    # print(f"Def display: {header = }")
    separator = '-'*16 + '|' + '-'*11
    # print(f"Def display: {separator = }")
    body = ''
    for key, value in counts.items():
        # print(f"Def display: {key = }{value = }")
        count_string = f"{key:<15} | {value:<10}\n"
        body += count_string

    display_log = '\n'.join([header, separator, body])
    # print(f"Def display: {display_log = }")

    return display_log







def main():

    if len(sys.argv) < 2:
        user_input = 'logfile.log'
    else:
        user_input = sys.argv[1].lower()
    if len(sys.argv) == 3:
        level = sys.argv[2].lower()
    else:
        level = None

    path_name = Path(user_input)
    # print(path_name, type(path_name), level, type(level))
    log_list = load_logs(path_name)
    # print(f"Main: {log_list = }")

    count_dict = count_logs_by_level(log_list)
    # print(f"Main: {count_dict = }")

    display_log = display_log_counts(count_dict)
    print(display_log)

    if level:   # 2024-01-22 09:00:45 - Database connection failed.
        filter_list = filter_logs_by_level(log_list, level)
        # print(f"Main: {filter_list = }")
        for data_dict in filter_list:
            print(f"{data_dict['date']} {data_dict['time']} - {data_dict['message']}")


if __name__ == '__main__':
    main()
