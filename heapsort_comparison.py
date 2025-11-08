"""
Description:
Implements Heapsort, Merge Sort, and Randomized Quicksort for performance comparison.
Generates timing results and saves them to sorting_timings_summary.csv.
"""

import random
import time
from typing import List
import pandas as pd

# ==========================
#  HEAPSORT IMPLEMENTATION
# ==========================
def heapify(arr: List[int], n: int, i: int):
    """Maintain the max-heap property for subtree rooted at index i."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapsort(arr: List[int]) -> List[int]:
    """Perform heapsort and return a sorted array."""
    a = arr[:]
    n = len(a)

    # Build a max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    # Extract elements from heap one by one
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0)
    return a

# ==========================
#  MERGE SORT IMPLEMENTATION
# ==========================
def merge_sort(arr: List[int]) -> List[int]:
    """Recursive merge sort implementation."""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

# ==========================
#  RANDOMIZED QUICKSORT
# ==========================
def quicksort(arr: List[int]) -> List[int]:
    """Randomized quicksort implementation."""
    if len(arr) <= 1:
        return arr[:]
    pivot = random.choice(arr)
    lows = [x for x in arr if x < pivot]
    pivots = [x for x in arr if x == pivot]
    highs = [x for x in arr if x > pivot]
    return quicksort(lows) + pivots + quicksort(highs)

# ==========================
#  PERFORMANCE TESTING
# ==========================
def time_algorithm(alg, arr):
    start = time.perf_counter()
    alg(arr)
    return time.perf_counter() - start

def compare_algorithms():
    """Compare Heapsort, Quicksort, and Merge Sort under various distributions."""
    sizes = [1000, 5000, 20000]
    distributions = {
        "random": lambda n: [random.randint(0, n) for _ in range(n)],
        "sorted": lambda n: list(range(n)),
        "reverse": lambda n: list(range(n, 0, -1))
    }

    results = []
    for n in sizes:
        for dist_name, gen in distributions.items():
            arr = gen(n)
            for _ in range(3):  # repeat for stability
                results.append({
                    "size": n,
                    "distribution": dist_name,
                    "heapsort_sec": time_algorithm(heapsort, arr),
                    "quicksort_sec": time_algorithm(quicksort, arr),
                    "merge_sort_sec": time_algorithm(merge_sort, arr)
                })

    df = pd.DataFrame(results)
    summary = df.groupby(["size", "distribution"]).mean().reset_index()
    summary.to_csv("sorting_timings_summary.csv", index=False)
    print(summary)
    return summary

# ==========================
#  MAIN EXECUTION
# ==========================
if __name__ == "__main__":
    # Verify correctness
    sample = [5, 3, 8, 1, 2, 9, 4]
    assert heapsort(sample) == sorted(sample)
    assert merge_sort(sample) == sorted(sample)
    assert quicksort(sample) == sorted(sample)

    print("All sorting tests passed. Running comparisons...")
    compare_algorithms()
