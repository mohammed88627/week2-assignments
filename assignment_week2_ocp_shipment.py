# WAGON_CAPACITY = 70
# LOADING_RATE = 140
# MINUTES_PER_HOUR = 60
"""Scenario
You are working as a junior IT analyst for OCP in Morocco. A phosphate shipment must be transported from a production site to a storage terminal. Your task is to calculate how many train wagons are required, how much phosphate remains after filling complete wagons, and how long the loading and transportation operations will take.
Hypotheses
• One train wagon can carry 70 tons of phosphate.
• One loading system can load 140 tons per hour.
• Assume that the loading speed remains constant.
• Ignore loading interruptions and operational delays.
Instructions
Write a Python program named ocp_shipment.py.
Ask the User to Enter
• The total quantity of phosphate to transport, in tons.
• The number of available train wagons.
• The distance between the production site and the terminal, in kilometers.
• The average train speed, in km/h.
Use the Following Constants
WAGON_CAPACITY = 70
LOADING_RATE = 140
MINUTES_PER_HOUR = 60
Calculate and Display
• The number of full wagons that can be filled.
• The quantity of phosphate remaining after filling the full wagons.
• The total number of wagons needed, including a partially filled wagon if necessary.
• The number of unused wagons from the available fleet.
• The total loading time in hours.
• The total loading time in minutes.
• The estimated train travel time from the production site to the terminal, in hours.
• The combined loading and travel time."""

# constant declaration 
WAGON_CAPACITY = 70
LOADING_RATE = 140
MINUTES_PER_HOUR = 60
# data entry 
total_phosphat_quantity_ton = float(input(f"enter the total quantity of phosphat to transport, in tons : "))
number_availlable_wagons = int(input(f"enter the number of availlable wagons : "))
distance_site_terminal = float(input(f"enter the distance between the production site and terminal in Km : "))
average_train_speed = float(input(f"enter the average train speed in KM/h : "))
#claculation 
full_wagons = total_phosphat_quantity_ton // WAGON_CAPACITY 
quantity_phosphate_remaining_after_filling = total_phosphat_quantity_ton  % WAGON_CAPACITY 
total_number_wagon_needed = full_wagons +( (total_phosphat_quantity_ton  % WAGON_CAPACITY )  > 0)
unused_wagon = number_availlable_wagons - total_number_wagon_needed
total_loading_time_hours = total_phosphat_quantity_ton / LOADING_RATE
total_loading_time_minutes = total_loading_time_hours * 60 
estimated_train_travel_time_from_site_to_terminal_hours = distance_site_terminal / average_train_speed
combined_loading_travel_time = estimated_train_travel_time_from_site_to_terminal_hours + total_loading_time_hours
"""diplaying : 
The number of full wagons that can be filled / The quantity of phosphate remaining after filling the full wagons.
The total number of wagons needed, including a partially filled wagon if necessary.
The number of unused wagons from the available fleet.
The total loading time in hours.
The total loading time in minutes.
The estimated train travel time from the production site to the terminal, in hours.
The combined loading and travel time """

print(f"full_wagons used is {int(full_wagons)}")
print(f"total wagon needed is {int(total_number_wagon_needed)}")
print(f"the number of unused wagons from the availlable fleet is {int(unused_wagon)}")
print(f"The total loading time in hours {round(total_loading_time_hours,2)} h")
print(f"The total loading time in minutess {round(total_loading_time_minutes,2)} min")
print(f"The estimated train travel time from the production site to the terminal, in hours is  {round(estimated_train_travel_time_from_site_to_terminal_hours,2)} h")
print(f"The combined loading and travel time is {round(combined_loading_travel_time,2)} h")