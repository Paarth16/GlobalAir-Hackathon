import collections
import heapq
import random
from data_loader import load_data

class FlightNetwork:
    def __init__(self, airports, routes):
        if not airports or not routes:
            raise ValueError("Airports and routes data cannot be empty.")

        self.airports = airports
        self.adjacency_list = collections.defaultdict(list)
        self.all_routes_list = [] 
        self._airports_by_iata = {data['iata'].lower(): key for key, data in airports.items() if data['iata'] != '\\N'}
        
        print("Building flight network graph with simulated costs...")
        for route in routes:
            source_id = route['source_id']
            dest_id = route['dest_id']
            weights = {
                'distance': route['distance'],
                'cost': route['distance'] * random.uniform(0.15, 0.30),
                'time': (route['distance'] / 800) * 60
            }
            self.adjacency_list[source_id].append((dest_id, weights))
            self.all_routes_list.append((source_id, dest_id, weights))
        print("-> Flight network graph built successfully.")

    def get_airport_id(self, name_or_iata):
        search_key = name_or_iata.lower()
        if search_key in self._airports_by_iata:
            return self._airports_by_iata[search_key]
        for airport_id, data in self.airports.items():
            if search_key in data['name'].lower():
                return airport_id
        return None

    def get_airport_info(self, airport_id):
        return self.airports.get(airport_id)

    def find_shortest_path(self, start_name_or_iata, end_name_or_iata, weight_by='distance'):
        start_id = self.get_airport_id(start_name_or_iata)
        end_id = self.get_airport_id(end_name_or_iata)
        if not start_id or not end_id: return None, float('inf')
        distances = {aid: float('inf') for aid in self.airports}
        distances[start_id] = 0
        previous_nodes = {aid: None for aid in self.airports}
        pq = [(0, start_id)]
        while pq:
            dist, current_id = heapq.heappop(pq)
            if dist > distances[current_id]: continue
            if current_id == end_id: break
            for neighbor_id, weights in self.adjacency_list.get(current_id, []):
                new_dist = dist + weights.get(weight_by, float('inf'))
                if new_dist < distances[neighbor_id]:
                    distances[neighbor_id] = new_dist
                    previous_nodes[neighbor_id] = current_id
                    heapq.heappush(pq, (new_dist, neighbor_id))
        path = []
        curr = end_id
        while curr:
            path.append(curr)
            curr = previous_nodes[curr]
        path.reverse()
        return (path, distances[end_id]) if path and path[0] == start_id else (None, float('inf'))

    def find_path_bellman_ford(self, start_name_or_iata, end_name_or_iata, weight_by='cost'):
        start_id = self.get_airport_id(start_name_or_iata)
        end_id = self.get_airport_id(end_name_or_iata)
        if not start_id or not end_id: return None, float('inf'), False

        distances = {aid: float('inf') for aid in self.airports}
        predecessors = {aid: None for aid in self.airports}
        distances[start_id] = 0

        num_airports = len(self.airports)
        for _ in range(num_airports - 1):
            for u, v, weights in self.all_routes_list:
                weight = weights.get(weight_by, float('inf'))
                if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    predecessors[v] = u

        for u, v, weights in self.all_routes_list:
            if distances[u] != float('inf') and distances[u] + weights.get(weight_by, float('inf')) < distances[v]:
                return None, float('inf'), True 

        path = []
        curr = end_id
        while curr is not None:
            path.append(curr)
            curr = predecessors[curr]
        path.reverse()

        if path and path[0] == start_id:
            return path, distances[end_id], False
        else:
            return None, float('inf'), False


    def find_paths_with_constraints(self, start_name_or_iata, end_name_or_iata, constraints):
        start_id = self.get_airport_id(start_name_or_iata)
        end_id = self.get_airport_id(end_name_or_iata)
        if not start_id or not end_id: return []
        found_paths = []
        self._dfs_constrained(start_id, end_id, constraints, [start_id], 0, 0, found_paths, {start_id})
        return found_paths

    def _dfs_constrained(self, current_id, end_id, constraints, current_path, current_cost, current_time, found_paths, visited):
        if current_id == end_id:
            found_paths.append({'path': list(current_path), 'cost': current_cost, 'time': current_time})
            return
        if len(current_path) > constraints.get('max_hops', float('inf')) or current_cost > constraints.get('max_cost', float('inf')):
            return
        for neighbor_id, weights in self.adjacency_list.get(current_id, []):
            if neighbor_id not in visited:
                new_cost = current_cost + weights.get('cost', 0)
                new_time = current_time + weights.get('time', 0)
                if neighbor_id != end_id: new_time += constraints.get('max_layover_minutes', 180)
                if new_cost > constraints.get('max_cost', float('inf')) or new_time > constraints.get('max_total_time_minutes', float('inf')):
                    continue
                visited.add(neighbor_id)
                current_path.append(neighbor_id)
                self._dfs_constrained(neighbor_id, end_id, constraints, current_path, new_cost, new_time, found_paths, visited)
                current_path.pop()
                visited.remove(neighbor_id)


if __name__ == '__main__':
    all_airports, all_routes = load_data()
    if not all_airports or not all_routes: exit()
    flight_network = FlightNetwork(all_airports, all_routes)

    print("\n--- Testing Bellman-Ford Algorithm ---")
    start_airport = "SYD" 
    end_airport = "JFK"   

    print(f"Finding cheapest route from {start_airport} to {end_airport} using Bellman-Ford...")
    path_ids, total_cost, neg_cycle = flight_network.find_path_bellman_ford(start_airport, end_airport, weight_by='cost')

    if neg_cycle:
        print("\nError: A negative weight cycle was detected. Cannot find a reliable shortest path.")
    elif path_ids:
        print(f"\nRoute Found! Total Cost: ${total_cost:.2f}")
        print("Path:")
        for i, airport_id in enumerate(path_ids):
            info = flight_network.get_airport_info(airport_id)
            print(f"  {i+1}. {info['name']} ({info['iata']})")
    else:
        print(f"\nNo route found between '{start_airport}' and '{end_airport}'.")
