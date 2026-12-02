# Задача №3167. Переставить min и max
#
# В списке все элементы различны. Поменяйте местами минимальный и максимальный элемент этого списка.
# Входные данные
#
# Вводится список чисел. Все числа списка находятся на одной строке.
# Выходные данные
#
# Выведите ответ на задачу.
# Примеры
# Входные данные
#
# 3 4 5 2 1
#
# Выходные данные
#
# 3 4 1 2 5

numbers = list(map(int, input().split()))

maximum = max(numbers)
minimum = min(numbers)

max_index = numbers.index(maximum)
min_index = numbers.index(minimum)

numbers[min_index], numbers[max_index] = numbers[max_index], numbers[min_index]

print(*numbers)