import random

print("--- Завдання 2: Матриця ---")

m = int(input("Введіть кількість рядків (m): "))
n = int(input("Введіть кількість стовпців (n): "))

# Генерація матриці
matrix = [[random.randint(1, 10) for _ in range(n)] for _ in range(m)]

print("\nЗгенерована матриця:")
for row in matrix:
    print(row)

product = 1

# Перебір елементів
for i in range(m):
    for j in range(n):
        # Перевірка на парність індексів
        if i % 2 == 0 and j % 2 == 0:
            product *= matrix[i][j]

print(f"\nДобуток елементів з парними індексами: {product}")