import random
import time
from algorithms import merge_sort, quick_sort, binary_search


# ---------- SORT BENCHMARK ---------- #

def benchmark_sort(sort_func, input_sizes, runs=5):
    times = []

    for n in input_sizes:
        total = 0

        for _ in range(runs):
            arr = [random.randint(0, n) for _ in range(n)]

            start = time.perf_counter()
            sort_func(arr)
            end = time.perf_counter()

            total += (end - start)

        avg_time = total / runs
        print(f"{sort_func.__name__} | n={n} | time={avg_time:.6f}s")
        times.append(avg_time)

    return times


# ---------- BINARY SEARCH BENCHMARK ---------- #

def benchmark_binary_search(input_sizes, runs=5):
    times = []

    for n in input_sizes:
        arr = list(range(n))
        total = 0

        for _ in range(runs):

            start = time.perf_counter()

            # run MANY searches to amplify time
            for _ in range(10000):
                target = random.randint(0, n - 1)
                binary_search(arr, target)

            end = time.perf_counter()

            total += (end - start)

        avg_time = total / runs
        print(f"binary_search | n={n} | time={avg_time:.6f}s")
        times.append(avg_time)

    return times

