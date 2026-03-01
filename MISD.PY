import multiprocessing
import random
import time

# Generate matrix
def generate_matrix(n):
    return [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]

# Instruction 1: Hitung jumlah semua elemen
def sum_matrix(matrix):
    total = 0
    for row in matrix:
        for value in row:
            total += value
    print("Sum:", total)

# Instruction 2: Cari nilai maksimum
def max_matrix(matrix):
    maximum = matrix[0][0]
    for row in matrix:
        for value in row:
            if value > maximum:
                maximum = value
    print("Max:", maximum)

# Instruction 3: Hitung rata-rata
def avg_matrix(matrix):
    total = 0
    count = 0
    for row in matrix:
        for value in row:
            total += value
            count += 1
    print("Average:", total / count)

if __name__ == "__main__":
    n = 500
    matrix = generate_matrix(n)

    start = time.time()

    # Multiple instruction, same data
    p1 = multiprocessing.Process(target=sum_matrix, args=(matrix,))
    p2 = multiprocessing.Process(target=max_matrix, args=(matrix,))
    p3 = multiprocessing.Process(target=avg_matrix, args=(matrix,))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    end = time.time()

    print("MISD Execution Time:", end - start)