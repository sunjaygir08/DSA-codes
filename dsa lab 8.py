import random
import time

# --- Bubble Sort ---
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped: break # Optimization for almost sorted arrays

# --- Selection Sort ---
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# --- Insertion Sort ---
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# --- Main Execution ---
# Generate a random array of 10 numbers between 1 and 100
original_arr = [random.randint(1, 100) for _ in range(10)]
print(f"Randomly Generated Array: {original_arr}\n")

sort_methods = [
    ("Bubble Sort", bubble_sort),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort)
]

for name, method in sort_methods:
    test_arr = original_arr.copy()
    start = time.perf_counter()
    method(test_arr)
    end = time.perf_counter()
    print(f"{name} Result: {test_arr}")
    print(f"Execution Time: {end - start:.10f} seconds\n")