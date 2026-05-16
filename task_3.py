"""
Завдання 3: Порівняння алгоритмів сортування
  — Insertion Sort (сортування вставками)
  — Merge Sort     (сортування злиттям)
  — Timsort        (вбудований Python: sorted() та list.sort())
"""

import random
import timeit
from typing import Callable


# ──────────────────────────────────────────────
# 1. Реалізації алгоритмів (з конспекту)
# ──────────────────────────────────────────────

def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    return merged


def timsort_sorted(arr):
    """Timsort через sorted() — повертає новий відсортований список."""
    return sorted(arr)


def timsort_sort(arr):
    """Timsort через .sort() — сортує список на місці."""
    arr.sort()
    return arr


# ──────────────────────────────────────────────
# 2. Допоміжні функції
# ──────────────────────────────────────────────

def measure_time(func: Callable, data: list, repeats: int = 5) -> float:
    """
    Вимірює середній час виконання функції сортування за допомогою timeit.

    data[:] — копія при кожному виклику, бо insertion_sort змінює
    список на місці. Без копії timeit сортував би вже відсортований
    масив і результат був би нечесним.
    """
    timer = timeit.Timer(lambda: func(data[:]))
    total = timer.timeit(number=repeats)
    return total / repeats


def generate_datasets(sizes: list[int]) -> dict[str, dict[int, list]]:
    """
    Генерує три типи наборів даних для кожного розміру:
      - Випадковий   : випадкові числа
      - Відсортований: вже відсортований масив
      - Зворотний    : відсортований у зворотному порядку
    """
    datasets: dict[str, dict[int, list]] = {
        "Випадковий": {},
        "Відсортований": {},
        "Зворотний": {},
    }
    for n in sizes:
        data = [random.randint(0, 10_000) for _ in range(n)]
        datasets["Випадковий"][n] = data
        datasets["Відсортований"][n] = sorted(data)
        datasets["Зворотний"][n] = sorted(data, reverse=True)
    return datasets


# ──────────────────────────────────────────────
# 3. Налаштування
# ──────────────────────────────────────────────

SIZES = [100, 1_000, 5_000, 10_000]

ALGORITHMS: dict[str, Callable] = {
    "Insertion Sort": insertion_sort,
    "Merge Sort":     merge_sort,
    "sorted()":       timsort_sorted,
    "list.sort()":    timsort_sort,
}

REPEATS_MAP: dict[int, int] = {
    100:    20,
    1_000:  10,
    5_000:   5,
    10_000:  3,
}

INSERTION_SLOW_THRESHOLD = 5_000

# Ширина колонки — однакова для всіх чотирьох алгоритмів
COL = 13


# ──────────────────────────────────────────────
# 4. Запуск та виведення результатів
# ──────────────────────────────────────────────

def run_benchmark() -> dict:
    """Запускає всі виміри і повертає результати."""
    random.seed(42)
    datasets = generate_datasets(SIZES)
    results: dict[str, dict[int, dict[str, float]]] = {}

    # Заголовок: дві колонки Timsort стоять поруч
    w = COL
    total = 14 + 9 + 2 + w * 4 + 9
    print("=" * total)
    print("Порівняння трьох алгоритмів сортування")
    print(f"{'':14} {'':>9}  "
          f"{'Insertion Sort':>{w}} {'Merge Sort':>{w}}  "
          f"{'── Timsort ──':^{w*2+1}}")
    print(f"{'Тип даних':14} {'Розмір':>9}  "
          f"{'(власний алг.)':>{w}} {'(власний алг.)':>{w}}  "
          f"{'sorted()':>{w}} {'list.sort()':>{w}}")
    print("=" * total)

    for dataset_name, size_map in datasets.items():
        for n, data in size_map.items():
            base_repeats = REPEATS_MAP.get(n, 3)
            times: dict[str, float] = {}

            for algo_name, func in ALGORITHMS.items():
                if func is insertion_sort and n > INSERTION_SLOW_THRESHOLD:
                    repeats = 1
                else:
                    repeats = base_repeats
                times[algo_name] = measure_time(func, data, repeats)

            print(
                f"{dataset_name:14} {n:>9,}  "
                f"{times['Insertion Sort']:>{w}.6f}s "
                f"{times['Merge Sort']:>{w}.6f}s  "
                f"{times['sorted()']:>{w}.6f}s "
                f"{times['list.sort()']:>{w}.6f}s"
            )
            results.setdefault(dataset_name, {})[n] = times
        print("-" * total)

    _print_speedup_table(results)
    return results


def _print_speedup_table(results: dict) -> None:
    """
    Виводить зведену таблицю прискорення.

    Для кожного методу Timsort показуємо порівняння з обома
    власними реалізаціями: Insertion Sort і Merge Sort.
    """
    # Колонки: sorted() vs Ins, sorted() vs Merge, sort() vs Ins, sort() vs Merge
    total = 14 + 9 + 2 + 18 + 18 + 16 + 16
    print("\n" + "=" * total)
    print("Прискорення Timsort відносно власних реалізацій")
    print("(у скільки разів Timsort швидший — емпіричне підтвердження)")
    print("=" * total)
    print(f"{'':14} {'':>9}  "
          f"{'── sorted() ──':^36}  "
          f"{'── list.sort() ──':^32}")
    print(f"{'Тип даних':14} {'Розмір':>9}  "
          f"{'vs Insertion Sort':>18} {'vs Merge Sort':>16}  "
          f"{'vs Insertion Sort':>18} {'vs Merge Sort':>16}")
    print("-" * total)

    for dataset_name, size_map in results.items():
        for n, times in size_map.items():
            ins  = times["Insertion Sort"]
            mrg  = times["Merge Sort"]
            srt  = times["sorted()"]
            srt2 = times["list.sort()"]
            print(
                f"{dataset_name:14} {n:>9,}  "
                f"{'x' + f'{ins/srt:.1f}':>18} "
                f"{'x' + f'{mrg/srt:.1f}':>16}  "
                f"{'x' + f'{ins/srt2:.1f}':>18} "
                f"{'x' + f'{mrg/srt2:.1f}':>16}"
            )
        print()


if __name__ == "__main__":
    run_benchmark()