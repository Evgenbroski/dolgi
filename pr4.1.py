#1. Дано целое число N (>0). Найти значение выражения 1.1 - 1.2 + 1.3 - ... (N слагаемых,знаки чередуются)

def alternating_sum(N):
    total_sum = 0
    for i in range(1, N + 1):
        term = 1 + i / 10
        if i % 2 == 1:
            total_sum += term
        else:
            total_sum -= term
    return total_sum

N = int(input("Введите число N: "))
result = alternating_sum(N)
print(f"Результат: {result}")
