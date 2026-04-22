import time

# 1. Create initial list of N numbers
n = int(input("Enter size of the list (N): "))
numbers = [int(input(f"Enter number {i+1}: ")) for i in range(n)]
print(f"Initial List: {numbers}")

# i) Insert an item
item_to_add = int(input("\nEnter item to insert: "))
pos_to_add = int(input("Enter index position for insertion: "))

start_ins = time.perf_counter()
numbers.insert(pos_to_add, item_to_add) # Built-in insertion
end_ins = time.perf_counter()

print(f"List after Insertion: {numbers}")
print(f"Insertion Time: {end_ins - start_ins:.10f} seconds")

# ii) Delete an item
item_to_del = int(input("\nEnter the value you want to delete: "))

start_del = time.perf_counter()
if item_to_del in numbers:
    numbers.remove(item_to_del) # Built-in deletion by value
    print(f"List after Deletion: {numbers}")
else:
    print("Item not found in list.")
end_del = time.perf_counter()

print(f"Deletion Time: {end_del - start_del:.10f} seconds")