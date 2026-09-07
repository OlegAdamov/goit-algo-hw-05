import sys
from pathlib import Path
from collections import Counter
from datetime import datetime

# Script for analyzing log files.


def input_error_parse(func):

    def inner(line: str) -> dict:
        line_func = func(line)
        try:
            if len(line_func['message']) == 0:
                raise ValueError
            level_info = list(filter(lambda level: line_func['level'] == level, ['INFO', 'ERROR', 'DEBUG', 'WARNING']))
            if len(level_info) < 1:
                raise ValueError
            datetime.strptime(line_func['date'], '%Y-%m-%d')
            datetime.strptime(line_func['time'], '%H:%M:%S')
        except ValueError:
            print(f"This line contains invalid data: {line.strip()}")
            return {}

        except Exception as e:
            print(f"Exeption in parsing: {e}")
            return {}

        return line_func

    return inner


# Function for parsing log file lines.
@input_error_parse
def parse_log_line(line: str) -> dict:  

    line_list = line.split(' ')
    log_dict = {}
    log_dict['date'] = line_list[0]
    log_dict['time'] = line_list[1]
    log_dict['level'] = line_list[2]
    log_dict['message'] = ' '.join(line_list[3:]).strip()
# This function need refactoring in short
    return log_dict

# Function for loading logs from a file.
def load_logs(file_path: str) -> list:

    log_list = []
    with open(file_path, 'r', encoding='utf-8') as file:

        for line in file:

            log_dict = parse_log_line(line)

            if not log_dict:
                continue

            log_list.append(log_dict)

    return log_list


def error_filter_logs(func):

    def inner(logs, level):

        try:
            filter_list = func(logs, level)
        except KeyError:
            print('Incorrect logging')
            return []

        return filter_list

    return inner


# Function for filtering logs by level.
@error_filter_logs
def filter_logs_by_level(logs: list, level: str) -> list:
    filter_list = list(filter(lambda log_dict: log_dict['level'] == level, logs))

    return filter_list


def error_count_logs(func: any) -> any:

    def inner(logs):

        try:
            count_list = func(logs)
        except KeyError:
            print('Incorrect logging')
            return {}
        return count_list

    return inner


# Function for counting records by logging level.
@error_count_logs
def count_logs_by_level(logs: list) -> dict:
    count_list = map(lambda log: log['level'], logs)
    count_dict = dict(Counter(count_list))

    return count_dict


# The function formats and outputs the results.
def display_log_counts(counts: dict): # The results should be presented in a table with the number of records for each level.

    header = f"{'Logging level':<15} | {'Quantity':<10}" # Logging level | Quantity

    separator = '-'*16 + '|' + '-'*11

    body = ''
    for key, value in counts.items():

        count_string = f"{key:<15} | {value:<10}\n"
        body += count_string

    display_log = '\n'.join([header, separator, body])

    return display_log


def errors_log(func):

    def inner():

        try:
            func()
        except FileNotFoundError as not_found:
            print(f"File not found: {not_found}")

    return inner


@errors_log
def main():

    if len(sys.argv) < 2:
        user_input = 'Try again'
    else:
        user_input = sys.argv[1].lower()
    if len(sys.argv) == 3:
        level = sys.argv[2].upper()
    else:
        level = None

    path_name = Path(user_input)

    log_list = load_logs(path_name)

    count_dict = count_logs_by_level(log_list)

    display_log = display_log_counts(count_dict)
    print(display_log)

    if level:   # 2024-01-22 09:00:45 - Database connection failed.
        filter_list = filter_logs_by_level(log_list, level)

        for data_dict in filter_list:
            print(f"{data_dict['date']} {data_dict['time']} - {data_dict['message']}")


if __name__ == '__main__':
    main()
