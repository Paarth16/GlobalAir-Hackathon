import random

class BaggageItem:
    def __init__(self, item_id, weight):
        self.id = item_id
        self.weight = weight

    def __repr__(self):
        return f"Baggage(ID: {self.id}, Weight: {self.weight}kg)"

def balance_baggage_dp(baggage_list):
    total_weight = sum(b.weight for b in baggage_list)
    target_sum = total_weight // 2

    dp = [[False] * (target_sum + 1) for _ in range(len(baggage_list) + 1)]
    for i in range(len(baggage_list) + 1):
        dp[i][0] = True 

    for i in range(1, len(baggage_list) + 1):
        bag = baggage_list[i-1]
        for w in range(1, target_sum + 1):
            if w >= bag.weight:
                dp[i][w] = dp[i-1][w] or dp[i-1][w - bag.weight]
            else:
                dp[i][w] = dp[i-1][w]

    actual_sum = 0
    for w in range(target_sum, -1, -1):
        if dp[len(baggage_list)][w]:
            actual_sum = w
            break

    group1, group2 = [], []
    w = actual_sum
    for i in range(len(baggage_list), 0, -1):
        bag = baggage_list[i-1]
        if dp[i-1][w]:
            group2.append(bag)
        else:
            group1.append(bag)
            w -= bag.weight
            
    return group1, group2

def balance_baggage_greedy(baggage_list):
    sorted_bags = sorted(baggage_list, key=lambda b: b.weight, reverse=True)
    
    group1, group2 = [], []
    weight1, weight2 = 0, 0

    for bag in sorted_bags:
        if weight1 <= weight2:
            group1.append(bag)
            weight1 += bag.weight
        else:
            group2.append(bag)
            weight2 += bag.weight
            
    return group1, group2

def print_partition_results(name, group1, group2):
    weight1 = sum(b.weight for b in group1)
    weight2 = sum(b.weight for b in group2)
    print(f"\n--- Results for {name} ---")
    print(f"Group 1 (Total Weight: {weight1}kg): {len(group1)} bags")
    print(f"Group 2 (Total Weight: {weight2}kg): {len(group2)} bags")
    print(f"Difference: {abs(weight1 - weight2)}kg")

if __name__ == '__main__':
    print("--- Testing Baggage Weight Balancer (SDE-2 Use Case) ---")

    baggage_items = [
        BaggageItem("BAG01", 23), BaggageItem("BAG02", 10),
        BaggageItem("BAG03", 15), BaggageItem("BAG04", 7),
        BaggageItem("BAG05", 29), BaggageItem("BAG06", 18),
        BaggageItem("BAG07", 5),   BaggageItem("BAG08", 12)
    ]
    print("Original Baggage List:")
    print(baggage_items)
    print(f"Total Weight: {sum(b.weight for b in baggage_items)}kg")

    dp_group1, dp_group2 = balance_baggage_dp(baggage_items)
    print_partition_results("Dynamic Programming (Optimal)", dp_group1, dp_group2)

    greedy_group1, greedy_group2 = balance_baggage_greedy(baggage_items)
    print_partition_results("Greedy Heuristic (Fast)", greedy_group1, greedy_group2)

    print("\n--> Baggage Balancer module test successful!")
