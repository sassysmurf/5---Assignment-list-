# Задача №358. Состязания - 3
# Числа по модулю не превышают 231-1.
#
# В метании молота состязается n спортcменов. Каждый из них сделал m бросков. Побеждает спортсмен, у которого максимален наилучший бросок. Если таких несколько, то из них побеждает тот, у которого наилучшая сумма результатов по всем попыткам. Если и таких несколько, победителем считается спортсмен с минимальным номером. Определите номер победителя соревнований.
# Входные данные
#
# Программа получает на вход два числа n и m, являющиеся числом строк и столбцов в массиве. Далее во входном потоке идет n строк по m чисел, являющихся элементами массива.
# Выходные данные
#
# Программа должна вывести одно число - номер победителя соревнований. Не забудьте, что  строки  (спортсмены) нумеруются с 0.
# Примеры
# Входные данные
#
# 3 3
# 1 2 7
# 1 3 5
# 4 1 6
#
# Выходные данные
#
# 0

n, m = map(int, input().split())

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

max_throw = max(matrix[0])
max_total = sum(matrix[0])
winner = 0

for i in range(1, n):
    current_max = max(matrix[i])
    current_total = sum(matrix[i])

    if current_max > max_throw:
        max_throw = current_max
        max_total = current_total
        winner = i

    elif max_throw == current_max:
        if current_total > max_total:
            max_total = current_total
            max_throw = current_max
            winner = i

print(winner)
