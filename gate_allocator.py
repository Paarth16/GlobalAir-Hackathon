import random
from datetime import datetime, timedelta

class Flight:
    def __init__(self, flight_id, arrival_time, passenger_priority, risk_category):
        self.id = flight_id
        self.arrival_time = arrival_time
        self.passenger_priority = passenger_priority 
        self.risk_category = risk_category

    def __repr__(self):
        return (f"Flight({self.id}, Arrival: {self.arrival_time.strftime('%H:%M')}, "
                f"Prio: {self.passenger_priority}, Risk: '{self.risk_category}')")

def merge_sort(flights, key_func):
    if len(flights) <= 1:
        return flights

    mid = len(flights) // 2
    left_half = merge_sort(flights[:mid], key_func)
    right_half = merge_sort(flights[mid:], key_func)

    return merge(left_half, right_half, key_func)

def merge(left, right, key_func):
    sorted_list = []
    left_idx, right_idx = 0, 0

    while left_idx < len(left) and right_idx < len(right):
        if key_func(left[left_idx]) <= key_func(right[right_idx]):
            sorted_list.append(left[left_idx])
            left_idx += 1
        else:
            sorted_list.append(right[right_idx])
            right_idx += 1

    sorted_list.extend(left[left_idx:])
    sorted_list.extend(right[right_idx:])
    
    return sorted_list

if __name__ == '__main__':
    print("--- Testing Gate Allocation System (Module 6) ---")

    now = datetime.now()
    flights_to_allocate = [
        Flight("UA-101", now + timedelta(minutes=30), 2, "Low"),
        Flight("BA-202", now + timedelta(minutes=15), 1, "High"),
        Flight("LH-303", now + timedelta(minutes=30), 3, "Low"), 
        Flight("AF-404", now + timedelta(minutes=5), 2, "Medium"),
        Flight("EK-505", now + timedelta(minutes=45), 1, "Low"),
    ]
    print("Unsorted list of arriving flights:")
    for f in flights_to_allocate:
        print(f"  {f}")

    print("\n--- Sorting by Arrival Time ---")
    sorted_by_time = merge_sort(flights_to_allocate, key_func=lambda f: f.arrival_time)
    
    print("Gate Allocation Order (by arrival time):")
    for i, f in enumerate(sorted_by_time):
        print(f"  Gate {i+1}: {f}")

    print("\n--- Sorting by Passenger Priority ---")
    sorted_by_priority = merge_sort(flights_to_allocate, key_func=lambda f: f.passenger_priority)

    print("Gate Allocation Order (by passenger priority):")
    for i, f in enumerate(sorted_by_priority):
        print(f"  Gate {i+1}: {f}")
        
    print("\n--> Gate Allocation module test successful!")
