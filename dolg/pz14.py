import re
from datetime import datetime

def find_dates(file_path):
    with open(file_path, 'r') as file:
        content = file.read()

    pattern_dd_mm_yyyy = r'\b(d{2}).(d{2}).(d{4})\b'
    pattern_dd_mm_yyyy_slash = r'\b(d{2})/(d{2})/(d{4})\b'

    dates_dd_mm_yyyy = re.findall(pattern_dd_mm_yyyy, content)
    dates_dd_mm_yyyy_slash = re.findall(pattern_dd_mm_yyyy_slash, content)

    count_dot_format = len(dates_dd_mm_yyyy)
    count_slash_format = len(dates_dd_mm_yyyy_slash)

    formatted_dates_february = []

    for day, month, year in dates_dd_mm_yyyy + dates_dd_mm_yyyy_slash:
        if month == '02':
            if len(year) == 2:
                year = '20' + year
            try:
                date_obj = datetime(int(year), int(month), int(day))
                formatted_dates_february.append(date_obj.strftime('%d/%m/%Y'))
            except ValueError:
                continue
    return count_dot_format, count_slash_format, formatted_dates_february


def write_february_dates_to_file(output_file_path, february_dates):
    with open(output_file_path, 'w') as file:
        for date in february_dates:
            file.write(date + '\n')

input_file_path = 'dates.txt'
output_file_path = 'february_dates.txt'

count_dot_format, count_slash_format, february_dates = find_dates(input_file_path)

print(f"Количество дат в формате ДД.ММ.ГГГГ: {count_dot_format}")
print(f"Количество дат в формате ДД/ММ/ГГГГ: {count_slash_format}")

write_february_dates_to_file(output_file_path, february_dates)

print(f"Даты февраля записаны в файл {output_file_path}.")
