matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
N = int(input("Введите номер столбца (начиная с 0): "))

if N < 0 or N >= len(matrix[0]):
    print("Неверный номер столбца.")
else:
    column_sum = 0
    column_product = 1

    for row in matrix:
        column_sum += row[N]
        column_product *= row[N]

    print(f"Сумма элементов столбца {N}: {column_sum}")
    print(f"Произведение элементов столбца {N}: {column_product}")