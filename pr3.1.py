#Даны три целых числа: A, B, C. Проверить истинность высказывания: «Каждое изчисел A, B, C положительное».
try:
    a = int(input("введите число А: " ))
    b = int(input("введите число B: " ))
    c = int(input("введите число C: " ))
    positive = a > 0 and b > 0 and c > 0
    print ("Каждое из чисел положительное", positive)

except ValueError:
        print("ошибка значения")
