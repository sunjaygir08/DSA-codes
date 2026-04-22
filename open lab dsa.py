import time

def is_prime(n):
    # Prime numbers are greater than 1
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 1. Take N names from user
n = int(input("How many names do you want to enter? "))
names = []
for i in range(n):
    name = input(f"Enter name for index {i}: ")
    names.append(name)

prime_names = []
other_names = []

# 2. Separate based on index
start_time = time.perf_counter()
for index in range(len(names)):
    if is_prime(index):
        prime_names.append(names[index])
    else:
        other_names.append(names[index])
end_time = time.perf_counter()

# 3. Print results
print("\n--- Results ---")
print(f"Names at Prime Indices: {prime_names}")
print(f"Other Names: {other_names}")
print(f"Execution Time: {end_time - start_time:.10f} seconds")