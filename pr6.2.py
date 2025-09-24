#Дан список размера N. Найти два соседних элемента, сумма которых максимальна,
#и вывести эти элементы в порядке возрастания их индексов.
def max_sum_neighbors(A):

    max_sum = float('-inf')
    max_index = 0
    for i in range(len(A) - 1):
        current_sum = A[i] + A[i + 1]
        if current_sum > max_sum:
            max_sum = current_sum
            max_index = i
    return A[max_index], A[max_index +1]


A = [1, 9, 3, 4, 5, 10, 1]
result = max_sum_neighbors(A)
print("Соседние элементы с максимальной суммой:", result)
