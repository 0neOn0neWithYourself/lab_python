import random
from turtle import right

random.seed(42)                      # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random":       BASE,                                   # случайные
    "B_sorted":       sorted(BASE),                           # отсортированы по возрастанию
    "C_reverse":      sorted(BASE, reverse=True),             # отсортированы по убыванию
    "D_nearly":       None,                                   # почти отсортированные (см. ниже)
    "E_dups":         [random.randint(0, 49) for _ in range(5000)],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i+1] = D[i+1], D[i]
DATA["D_nearly"] = D

def bubble_sort(a):
    gum = a.copy()
    n = len(gum)
    cmp_count = 0
    swap_count = 0
    for i in range(n):
        for L in range(0, n-i-1):
            cmp_count += 1
            if gum[L] > gum[L+1]:
                gum[L], gum[L+1] = gum[L+1], gum[L]
                swap_count += 1
    return gum, cmp_count, swap_count

import random
import time
   
def bubble_sort_flag(gum):
    gum = gum.copy()
    n = len(gum)
    cmp_count = 0
    swap_count = 0
    for i in range(n):
        swapped = False
        for L in range(0, n-i-1):
            cmp_count += 1
            if gum[L] > gum[L+1]:
                gum[L], gum[L+1] = gum[L+1], gum[L]
                swap_count += 1
                swapped = True
        if not swapped:
            break
    return gum, cmp_count, swap_count

def shaker_sort(gum):
    gum = gum.copy()
    cmp_count = 0
    swap_count = 0
    left = 0
    right = len(gum) - 1
    while left < right: 
        for L in range(left, right):
            cmp_count += 1
            if gum[L] > gum[L+1]:
                gum[L], gum[L+1] = gum[L+1], gum[L]
                swap_count += 1 
        right -= 1
        for L in range(right - 1, left - 1, -1):
            cmp_count += 1
            if gum[L] > gum[L+1]:
                gum[L], gum[L+1] = gum[L+1], gum[L]
                swap_count += 1
        left += 1
    return gum, cmp_count, swap_count

def main():
    random.seed(42)
BASE = [random.randint(0, 9999) for _ in range(5000)]

D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]

DATA = {
    "A_random": BASE,
    "B_sorted": sorted(BASE),
    "C_reverse": sorted(BASE, reverse=True),
    "D_nearly": D,
    "E_dups": [random.randint(0, 49) for _ in range(5000)],
}
for f in (bubble_sort, bubble_sort_flag, shaker_sort):
    for name, gum in DATA.items():
        s, c, sw = f(gum)
        assert s == sorted(gum), f"Ошибка на наборе {name} в {f.__name__}"
        print(f"{f.__name__} {name}: OK, сравнений {c}, обменов {sw}")
for f in (bubble_sort, bubble_sort_flag, shaker_sort):
    for name, gum in DATA.items():
        times = []
        for _ in range(3):
            t0 = time.perf_counter()
            f(gum)
            times.append(time.perf_counter() - t0)
        print(f"{f.__name__} {name}: {min(times):.3f} с")
if __name__ == "__main__":
    main()