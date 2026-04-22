import numpy as np
import matplotlib.pyplot as plt

# --- Parameters ---
days = 100                     # Total simulation duration
initial_inventory = 50
reorder_point = 20             # Place an order when inventory hits this level
order_quantity = 60            # Amount to order
lead_time = 3                  # Days it takes for the order to arrive
holding_cost_per_unit = 1
stockout_penalty = 50          # Cost per day if out of stock

# --- Initialization ---
inventory = initial_inventory
inventory_history = []
order_pending = False
delivery_day = -1
total_holding_cost = 0
total_stockout_cost = 0

# --- Simulation Loop ---
for day in range(days):
    # 1. Generate Daily Demand (Poisson distribution)
    daily_demand = np.random.poisson(10)
    
    # 2. Process Demand
    if inventory >= daily_demand:
        inventory -= daily_demand
    else:
        # Stockout occurred
        inventory = 0
        total_stockout_cost += stockout_penalty
        
    # 3. Check for Deliveries
    if order_pending and day == delivery_day:
        inventory += order_quantity
        order_pending = False
        
    # 4. Reorder Logic
    if inventory <= reorder_point and not order_pending:
        order_pending = True
        delivery_day = day + lead_time
        
    # 5. Accumulate Costs
    total_holding_cost += inventory * holding_cost_per_unit
    inventory_history.append(inventory)

# --- Results ---
print(f"Total Holding Cost: ${total_holding_cost}")
print(f"Total Stockout Penalties: ${total_stockout_cost}")
print(f"Total Operational Cost: ${total_holding_cost + total_stockout_cost}")

# Visualization
plt.figure(figsize=(12, 5))
plt.plot(inventory_history, label='Inventory Level', color='blue')
plt.axhline(y=reorder_point, color='red', linestyle='--', label='Reorder Point')
plt.title('Supply Chain Simulation: Inventory Levels Over 100 Days')
plt.xlabel('Day')
plt.ylabel('Units in Stock')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()