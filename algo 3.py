import time

# Function Definitions
def check_sorted(lst):
    """Check if a list is sorted in ascending order."""
    return lst == sorted(lst)

def linear_search(lst, target):
    """Perform linear search to find target in list."""
    for i, element in enumerate(lst):
        if element == target:
            return i
    return -1

def binary_search(lst, target):
    """Perform binary search to find target in sorted list."""
    left, right = 0, len(lst) - 1
    while left <= right:
        mid = (left + right) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# User Input
user_data = [int(x) for x in input("Enter list elements (space separated): ").split()]
search_item = int(input("Enter the item to search: "))

# Task (a): Check Sort Status
is_sorted = check_sorted(user_data)
print(f"\nIs the list sorted? {is_sorted}")

# Task (b): Execute Algorithms
# 1. Linear Search (Always executes)
t1_start = time.perf_counter()
res_lin = linear_search(user_data, search_item)
t1_end = time.perf_counter()
print(f"Linear Search Time: {t1_end - t1_start:.10f} seconds")
print(f"Linear Search Result: {res_lin}")

# 2. Binary Search (Only if sorted)
if is_sorted:
    t2_start = time.perf_counter()
    res_bin = binary_search(user_data, search_item)
    t2_end = time.perf_counter()
    print(f"Binary Search Time: {t2_end - t2_start:.10f} seconds")
    print(f"Binary Search Result: {res_bin}")
else:
    print("Binary Search skipped: List is not sorted.")