import random


def generate_random_sequence(n, lower_bound=-100, upper_bound=100):

    return [random.randint(lower_bound, upper_bound) for _ in range(n)]


def filter_positive_numbers(sequence):
    return [num for num in sequence if num > 0]


def main():
    N = int(input("Введите количество случайных целых чисел (N): "))

    random_sequence = generate_random_sequence(N)

    positive_numbers = filter_positive_numbers(random_sequence)

    print(f"Исходная последовательность: {random_sequence}")
    print(f"Положительные числа: {positive_numbers}")
    print(f"Количество положительных чисел: {len(positive_numbers)}")


if __name__ == "__main__":
    main()
