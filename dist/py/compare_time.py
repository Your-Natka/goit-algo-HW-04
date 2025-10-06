import random
import timeit
from .sorting_algorithms import insertion_sort, merge_sort


def timsort(arr):
    return sorted(arr)


def compare_algorithms():
    sizes = [1000, 5000, 10000]
    for size in sizes:
        data = [random.randint(0, 10000) for _ in range(size)]
        print(f"\n=== Тест на {size} елементів ===")
        for name, func in [
            ("Insertion Sort", insertion_sort),
            ("Merge Sort", merge_sort),
            ("Timsort (Python)", timsort)
        ]:
            arr_copy = data.copy()
            time = timeit.timeit(lambda: func(arr_copy), number=1)
            print(f"{name:<20}: {time:.5f} сек")


if __name__ == "__main__":
    compare_algorithms()