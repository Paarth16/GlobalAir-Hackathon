import time

class BaggageNode:
    def __init__(self, baggage_id, location):
        self.baggage_id = baggage_id
        self.location = location
        self.timestamp = time.time()
        self.prev = None
        self.next = None

    def __repr__(self):
        return (f"BaggageNode(ID: {self.baggage_id}, "
                f"Location: '{self.location}')")

class LostBaggageTracker:
    def __init__(self):
        self.baggage_map = {}

        self.head = None
        self.tail = None
        print("Lost Baggage Tracker system initialized.")

    def add_baggage(self, baggage_id, location="Check-in"):
        if baggage_id in self.baggage_map:
            print(f"Error: Baggage ID {baggage_id} already exists.")
            return

        new_node = BaggageNode(baggage_id, location)
        
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else: 
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        self.baggage_map[baggage_id] = new_node
        print(f"-> Added {new_node}")

    def find_baggage(self, baggage_id):
        if baggage_id not in self.baggage_map:
            return None
        return self.baggage_map[baggage_id]

    def update_baggage_location(self, baggage_id, new_location):
        node_to_update = self.find_baggage(baggage_id)
        if node_to_update:
            old_location = node_to_update.location
            node_to_update.location = new_location
            node_to_update.timestamp = time.time()
            print(f"-> Updated Baggage {baggage_id}: '{old_location}' -> '{new_location}'")
        else:
            print(f"Error: Could not find Baggage ID {baggage_id} to update.")

    def remove_baggage(self, baggage_id):
        node_to_remove = self.find_baggage(baggage_id)
        if not node_to_remove:
            print(f"Error: Could not find Baggage ID {baggage_id} to remove.")
            return

        if node_to_remove.prev:
            node_to_remove.prev.next = node_to_remove.next
        else:
            self.head = node_to_remove.next

        if node_to_remove.next:
            node_to_remove.next.prev = node_to_remove.prev
        else: 
            self.tail = node_to_remove.prev

        del self.baggage_map[baggage_id]
        print(f"-> Removed Baggage {baggage_id} from tracking.")

if __name__ == '__main__':
    print("--- Testing Lost Baggage Tracker (Module 4) ---")
    tracker = LostBaggageTracker()

    print("\n--- Step 1: Baggage Check-in ---")
    tracker.add_baggage("BAG-001")
    tracker.add_baggage("BAG-002")
    tracker.add_baggage("BAG-003")

    print("\n--- Step 2: Baggage Movement ---")
    tracker.update_baggage_location("BAG-001", "Security Scan")
    tracker.update_baggage_location("BAG-002", "Security Scan")
    tracker.update_baggage_location("BAG-001", "Gate A7")

    print("\n--- Step 3: Find a 'Lost' Bag ---")
    lost_bag_id = "BAG-002"
    print(f"Query: Where is baggage {lost_bag_id}?")
    found_node = tracker.find_baggage(lost_bag_id)
    if found_node:
        print(f"  -> Instant Lookup Result: {found_node}")
    else:
        print(f"  -> Could not find {lost_bag_id}.")

    print("\n--- Step 4: Baggage Claimed ---")
    tracker.remove_baggage("BAG-003")

    print("\n--- Current Baggage Flow (Linked List State) ---")
    current = tracker.head
    if not current:
        print("  No baggage currently in transit.")
    while current:
        print(f"  {current}", end="")
        if current.next:
            print(" -> ", end="")
        current = current.next
    print("\n\n--> Lost Baggage Tracker module test successful!")

