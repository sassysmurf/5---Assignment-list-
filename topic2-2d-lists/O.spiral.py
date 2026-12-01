# Задача №1464. Спираль
# Числа по модулю не превышают 231-1.
#
# Требуется заполнить массив размера N × N единичками по спирали (начиная с верхнего левого угла по часовой стрелке, см. пример).
# Входные данные
#
# С клавиатуры вводится число N (нечетное, натуральное и не превышающее 50).
# Выходные данные
#
# Требуется вывести на экран построенную спираль.
# Примеры
# Входные данные
#
# 7
#
# Выходные данные
#
# 1111111
# 0000001
# 1111101
# 1000101
# 1011101
# 1000001
# 1111111


def spiral(n):
    matrix = [[0] * n for i in range(n)]

    top = 0
    bottom = n - 1
    left = 0
    right = n - 1

    while top <= bottom and left <= right:
        # Верхняя сторона
        for i in range(max(left -1, 0), right + 1):
            matrix[top][i] = 1
        top += 2

        # Правая сторона
        for j in range(top - 1, bottom + 1):
            matrix[j][right] = 1
        right -= 2

        # Нижняя сторона
        if top - 1 <= bottom:
            for k in range(right + 1, left - 1, -1):
                matrix[bottom][k] = 1
            bottom -= 2

        # Левая сторона
        if left <= right + 1:
            for l in range(bottom + 1, top - 1, -1):
                matrix[l][left] = 1
            left += 2
    return matrix


n = int(input())
for row in spiral(n):
    print(''.join(map(str, row)))
