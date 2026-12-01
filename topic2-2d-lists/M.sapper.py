# Задача №1444. Сапер
# Числа по модулю не превышают 231-1.
#
# Напишите программу, отображающую игровое поле для игры "Сапер".
# Входные данные
#
# Даны числа N и M (целые, положительные, не превышают 32) – количество строк и столбцов в поле соответственно, далее число W (целое, неотрицательное, не больше 1000) – количество мин на поле, далее следует W пар чисел, координаты мины на поле (первое число – строка, второе число – столбец).
# Выходные данные
#
# Требуется вывести на экран поле. Формат вывода указан в примере.
# Примеры
# Входные данные
#
# 3 2
# 2
# 1 1
# 2 2
#
# Выходные данные
#
# * 2
# 2 *
# 1 1
#
# Входные данные
#
# 2 2
# 0
#
# Выходные данные
#
# 0 0
# 0 0

N, M = map(int, input().split()) #rows, cols
W = int(input()) #mines


matrix = [[0] * M for i in range(N)]


for i in range(W):
    row, col = map(int, input().split()) #row and colum coordinate numbers
    matrix[row-1][col-1] = "*"

for i in range(N):
    for j in range(M):
        if matrix[i][j] == "*":
            continue

        count = 0
        # finding directions
        for di in range(-1, 2):
            for dj in range(-1, 2):
                s = i + di
                k = j + dj
                if 0 <= s < N and 0 <= k < M:
                    if matrix[s][k] == "*":
                        count += 1

        matrix[i][j] = count

for row in matrix:
    print(*row)