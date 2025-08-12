import heapq
import random
import time

class Baggage:
    def __init__(self, baggage_id, priority_score):
        self.id = baggage_id
        self.priority_score = priority_score

    def __repr__(self):
        return f"Baggage(ID: {self.id}, Priority: {self.priority_score})"
    
    def __lt__(self, other):
        return self.priority_score < other.priority_score

class TreeNode:
    def __init__(self, baggage_item):
        self.baggage = baggage_item
        self.left = None
        self.right = None

class BaggageBST:
    def __init__(self):
        self.root = None

    def insert(self, baggage_item):
        if self.root is None:
            self.root = TreeNode(baggage_item)
        else:
            self._insert_recursive(self.root, baggage_item)

    def _insert_recursive(self, current_node, baggage_item):
        if baggage_item.id < current_node.baggage.id:
            if current_node.left is None:
                current_node.left = TreeNode(baggage_item)
            else:
                self._insert_recursive(current_node.left, baggage_item)
        else:
            if current_node.right is None:
                current_node.right = TreeNode(baggage_item)
            else:
                self._insert_recursive(current_node.right, baggage_item)

    def in_order_traversal(self):
        yield from self._in_order_recursive(self.root)

    def _in_order_recursive(self, current_node):
        if current_node is not None:
            yield from self._in_order_recursive(current_node.left)
            yield current_node.baggage
            yield from self._in_order_recursive(current_node.right)

class BaggagePriorityQueue:
    def __init__(self):
        self.heap = []

    def add_bag(self, baggage_item):
        heapq.heappush(self.heap, baggage_item)

    def get_most_urgent_bag(self):
        if not self.heap:
            return None
        return heapq.heappop(self.heap)

    def is_empty(self):
        return len(self.heap) == 0


if __name__ == '__main__':
    print("--- Testing Baggage Flow System (Module 3) ---")

    print("\n1. Testing Binary Search Tree for baggage categorization...")
    bst = BaggageBST()
    baggage_ids_to_insert = [50, 30, 70, 20, 40, 60, 80]
    for bag_id in baggage_ids_to_insert:
        bst.insert(Baggage(bag_id, bag_id))
    
    print("Baggage sorted by ID (using in-order traversal):")
    for bag in bst.in_order_traversal():
        print(f"  -> {bag}")

    print("\n2. Testing Min Heap (Priority Queue) for urgent baggage handling...")
    pq = BaggagePriorityQueue()
    
    print("Adding bags to the priority queue...")
    pq.add_bag(Baggage(101, 25))
    pq.add_bag(Baggage(102, 5))  
    pq.add_bag(Baggage(103, 15)) 
    pq.add_bag(Baggage(104, 2))  
    pq.add_bag(Baggage(105, 20)) 

    print("Processing bags based on urgency (most urgent first):")
    while not pq.is_empty():
        urgent_bag = pq.get_most_urgent_bag()
        print(f"  -> Processing {urgent_bag}")

    print("\n--> Baggage System module test successful!")
