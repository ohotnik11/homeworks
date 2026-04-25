ROAD_LENGTH = 10_000


def rightmost_leq(arr, x):
    """
    Возвращает количество элементов <= x в отсортированном arr.
    Здесь используется бинарный поиск по индексу.
    """
    left = 0
    right = len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] <= x:
            left = mid + 1
        else:
            right = mid
    return left


with open("26.txt", "r", encoding="utf-8") as f:
    n = int(f.readline())
    segments = []
    for _ in range(n):
        start, length = map(int, f.readline().split())
        end = start + length
        segments.append((start, end))

# Сортируем по правой границе, чтобы удобно искать предыдущий совместимый отрезок.
segments.sort(key=lambda x: x[1])
ends = [end for _, end in segments]

# best_count[i], best_end[i] — лучший результат по первым i отрезкам (0..i-1):
# 1) максимум количества заявок
# 2) при равенстве — максимальный конец последнего выбранного отрезка
best_count = [0] * (n + 1)
best_end = [0] * (n + 1)

for i in range(1, n + 1):
    start_i, end_i = segments[i - 1]

    # j — сколько первых отрезков можно рассмотреть до текущего,
    # чтобы конец <= start_i (касание концом допустимо).
    j = rightmost_leq(ends, start_i)

    # Знаем что при j первый отрезков меньше start_i наибольшее количество отрезков,
    # которые можно взять это best_count[j] и +1 отрезок [start_i, end_i]
    take_count = best_count[j] + 1
    take_end = end_i

    # Не берём текущий отрезок, тогда лучший результат это предыдущий отрезок
    skip_count = best_count[i - 1]
    skip_end = best_end[i - 1]

    # Выбираем лексикографически лучший вариант:
    # сначала большее количество, затем больший конец.
    # Обновляем состояние для i-го отрезка
    if take_count > skip_count or (take_count == skip_count and take_end > skip_end):
        best_count[i] = take_count
        best_end[i] = take_end
    else:
        best_count[i] = skip_count
        best_end[i] = skip_end

max_requests = best_count[n]
min_tail = ROAD_LENGTH - best_end[n]

print(max_requests, min_tail)
