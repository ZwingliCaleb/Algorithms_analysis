import matplotlib.pyplot as plt
from benchmark import benchmark_sort, benchmark_binary_search
from algorithms import merge_sort, quick_sort


def run_experiments():

    input_sizes = [1000, 2000, 5000, 10000, 20000]

    print("\nRunning Merge Sort...")
    merge_times = benchmark_sort(merge_sort, input_sizes)

    print("\nRunning Quick Sort...")
    quick_times = benchmark_sort(quick_sort, input_sizes)

    print("\nRunning Binary Search...")
    binary_times = benchmark_binary_search(input_sizes)

    # -------- SORT GRAPH -------- #
    plt.figure()
    plt.plot(input_sizes, merge_times, label="Merge Sort")
    plt.plot(input_sizes, quick_times, label="Quick Sort")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Sorting Algorithms Performance")
    plt.legend()
    plt.savefig("sorting_results.png")
    plt.show()

    # -------- BINARY SEARCH GRAPH -------- #
    plt.figure()
    plt.plot(input_sizes, binary_times, label="Binary Search")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Binary Search Performance")
    plt.legend()
    plt.savefig("binary_search_results.png")
    plt.show()


if __name__ == "__main__":
    run_experiments()
