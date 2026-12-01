# Задача №365. Заполнение спиралью
# Числа по модулю не превышают 231-1.
#
# Дано число n. Создайте массив A[2*n+1][2*n+1] и заполните его по спирали, начиная с числа 0 в центральной клетке A[n+1][n+1]. Спираль выходит вверх, далее закручивается против часовой стрелки.
# Входные данные
#
# Программа получает на вход одно число n.
# Выходные данные
#
# Программа должна вывести  полученный массив, отводя на вывод каждого числа ровно 3 символа.
# Примеры
# Входные данные
#
# 2
#
# Выходные данные
#
#  12 11 10  9 24
#  13  2  1  8 23
#  14  3  0  7 22
#  15  4  5  6 21
#  16 17 18 19 20


n = int(input()) # to enter a number
matrix = [[0] * (2*n+1) for i in range(2*n+1)] #creating matrix

# starting point (center)
i, j = n, n
matrix[i][j] = 0

# directions of up, left, down, right
directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]

#counters
steps = 1
num = 1

while num < (2*n+1)**2: # fills up 25 cells
    for index, (di, dj) in enumerate(directions): # goes through the direction list
        for step in range(steps):
            i += di
            j += dj # updates current position
            matrix[i][j] = num #puts the current number into that position
            num += 1
            if num == (2 * n + 1) ** 2:
                break
        if index % 2 == 1:
            steps += 1
        if num == (2 * n + 1) ** 2:
            break


for row in matrix:
    print(*(f'{x:3}' for x in row))
