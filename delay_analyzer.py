class DelayAnalyzer:
    def __init__(self, flight_network):

        self.flight_network = flight_network
        self.memo_cache = {}
        print("Delay Analyzer initialized.")

    def find_longest_delay_chain_from(self, start_id, path_visited):
        if start_id in path_visited:
            return 0, []

        if start_id in self.memo_cache:
            return self.memo_cache[start_id]

        path_visited.add(start_id)

        max_delay = 0
        best_path = [start_id]

        for neighbor_id, weights in self.flight_network.adjacency_list.get(start_id, []):
            current_flight_delay = weights.get('distance', 0)

            downstream_delay, downstream_path = self.find_longest_delay_chain_from(neighbor_id, path_visited)
            
            total_potential_delay = current_flight_delay + downstream_delay

            if total_potential_delay > max_delay:
                max_delay = total_potential_delay
                best_path = [start_id] + downstream_path

        path_visited.remove(start_id)

        self.memo_cache[start_id] = (max_delay, best_path)
        return max_delay, best_path

    def find_overall_longest_delay_chain(self):
        overall_max_delay = 0
        overall_best_path = []

        print("\nAnalyzing all possible delay chains... (This may take a moment)")
        all_airport_ids = list(self.flight_network.airports.keys())
        for i, airport_id in enumerate(all_airport_ids):
            if i % 500 == 0:
                print(f"  -> Progress: {i}/{len(all_airport_ids)} airports analyzed.")

            delay, path = self.find_longest_delay_chain_from(airport_id, set())
            if delay > overall_max_delay:
                overall_max_delay = delay
                overall_best_path = path
        
        print("  -> Analysis complete.")
        return overall_max_delay, overall_best_path


if __name__ == '__main__':
    from data_loader import load_data
    from graph import FlightNetwork

    print("--- Testing Historical Delay Analyzer (Module 5) ---")
    
    all_airports, all_routes = load_data()
    if not all_airports or not all_routes:
        exit()
    flight_network = FlightNetwork(all_airports, all_routes)
    analyzer = DelayAnalyzer(flight_network)
    max_delay, best_path = analyzer.find_overall_longest_delay_chain()

    if best_path:
        print("\n--- Longest Potential Delay Chain Found ---")
        print(f"Total Cumulative 'Delay' (based on distance): {max_delay:.2f} km")
        print("Path:")
        for i, airport_id in enumerate(best_path):
            info = flight_network.get_airport_info(airport_id)
            print(f"  {i+1}. {info['name']} ({info['iata']}), {info['country']}")
    else:
        print("Could not determine the longest delay chain.")

    print("\n--> Delay Analyzer module test successful!")
