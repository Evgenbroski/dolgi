import random


def create_numbers_file(filename, count=20):
    with open(filename, 'w') as f:
        numbers = [random.randint(-100, 100) for _ in range(count)]
        f.write(' '.join(map(str, numbers)))
    return numbers


def process_numbers_and_create_summary(input_filename, output_filename):
    with open(input_filename, 'r') as f:
        numbers = list(map(int, f.read().strip().split()))

    count = len(numbers)
    max_element = max(numbers)

    first_half = numbers[:count // 2]

    product_negative = 1
    has_negative = False
    for num in first_half:
        if num < 0:
            product_negative *= num
            has_negative = True

    if not has_negative:
        product_negative = 0

    with open(output_filename, 'w') as f:
        f.write(f"Исходные данные: {numbers}\n")
        f.write(f"Количество элементов: {count}\n")
        f.write(f"Максимальный элемент: {max_element}\n")
        f.write(f"Произведение элементов меньших 0 в первой половине: {product_negative}\n")


input_filename = 'numbers.txt'
output_filename = 'summary.txt'
numbers = create_numbers_file(input_filename)
process_numbers_and_create_summary(input_filename, output_filename)

print(f"Файл '{input_filename}' создан и обработан. Результаты записаны в '{output_filename}'.")

import string


def process_text_file(input_filename, output_filename):
    with open(input_filename, 'r') as f:
        lines = f.readlines()

    print("Содержимое файла:")
    for line in lines:
        print(line.strip())

    punctuation_count = sum(1 for char in ''.join(lines) if char in string.punctuation)
    print(f"\nКоличество знаков препинания: {punctuation_count}")

    with open(output_filename, 'w') as f:
        for line in reversed(lines):
            f.write(line)


input_text_filename = 'text18-2.txt'
output_text_filename = 'reversed_text.txt'
process_text_file(input_text_filename, output_text_filename)

print(f"Содержимое файла '{input_text_filename}' обработано. Результаты записаны в '{output_text_filename}'.")
