# Задача №363. Заполнение змейкой
# Числа по модулю не превышают 231-1.
#
# Даны числа n и m. Создайте массив A[n][m] и заполните его змейкой (см. пример).
# Входные данные
#
# Программа получает на вход два числа n и m.
# Выходные данные
#
# Программа должна вывести  полученный массив, отводя на вывод каждого числа ровно 3 символа.
# Примеры
# Входные данные
#
# 4 10
#
# Выходные данные
#
#   0  1  2  3  4  5  6  7  8  9
#  19 18 17 16 15 14 13 12 11 10
#  20 21 22 23 24 25 26 27 28 29
#  39 38 37 36 35 34 33 32 31 30


def table(matrix):
    for row in matrix:
        for element in row:
            print(f"{element:3}", end=" ")
        print()

n, m = map(int, input().split())

matrix = [[0] * m for i in range(n)]
count = 0

for i in range(n):
    if i % 2 == 0:
        for j in range(m):
            matrix[i][j] = count
            count += 1
    else:
        for j in range(m -1, -1, -1):
            matrix[i][j] = count
            count += 1

table(matrix)