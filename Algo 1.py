import time

def algorithm_a1_insert(T, ip, P): 
    result = T[:ip] + P + T[ip:]     # T[:ip] get string before insertion , T[ip:] get string after insertion 
    return result

T_input = "The founder of our country was Quaid-e-Azam"
ip_input = 12
P_input = "and first Governor General " 

start_time = time.perf_counter()
final_string = algorithm_a1_insert(T_input, ip_input, P_input)
end_time = time.perf_counter()
execution_time_seconds = end_time - start_time

# for output
print("--- Algorithm A1 Output ---")
print(f"Original Text: {T_input}")
print(f"Insertion Position: {ip_input}")
print(f"String to Insert: '{P_input}'")
print(f"Resulting Text: {final_string}")
print("-" * 27)
print(f"Execution Time: {execution_time_seconds:.10f} seconds")