# Пример двумерного списка (матрицы)
matrix = [
    [1, -2, 3],
    [-4, 5, -6],
    [7, -8, 9]
]

negative_elements = []

for row in matrix:
    for element in row:
        if element < 0:
            negative_elements.append(element)

print(f"Негативные элементы: {negative_elements}")
print(f"Размер полученного массива: {len(negative_elements)}")
