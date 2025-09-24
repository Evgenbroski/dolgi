# Составить функцию, которая выполнит суммирования числового ряда.
def sumPlus():

    total = 0
    for i in range(1, n + 1):
        total += i
    return total

n = int(input("введите число"))

print(f"Сумма числового ряда от 1 до {n}: {sumPlus()}")

