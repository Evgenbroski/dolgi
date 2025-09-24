#2. Дано целое число N (> 1). Вывести наибольшее из целых чисел K,
# для которых сумма 1 + 2 + ... + K будет меньше или равна N, и саму эту сумму
def find_max_k(N):
    K = 0
    total_sum = 0
    while total_sum + (K + 1) <= N:
        K += 1
        total_sum += K
    return K, total_sum

N = int(input("Введите число N: "))
K, total_sum = find_max_k(N)
print(f"Наибольшее K: {K}")
print(f"Сумма: {total_sum}")
