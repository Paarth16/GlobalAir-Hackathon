import csv
import os
from math import radians, sin, cos, sqrt, atan2

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371 

    lat1_rad = radians(lat1)
    lon1_rad = radians(lon1)
    lat2_rad = radians(lat2)
    lon2_rad = radians(lon2)

    dlon = lon2_rad - lon1_rad
    dlat = lat2_rad - lat1_rad

    a = sin(dlat / 2)**2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    distance = R * c
    return distance

def load_data():
    airports = {}
    
    routes = []

    base_dir = os.path.dirname(os.path.abspath(__file__))
    AIRPORTS_DATA_PATH = os.path.join(base_dir, 'datasets', 'airports.dat')
    ROUTES_DATA_PATH = os.path.join(base_dir, 'datasets', 'routes.dat')

    print("Loading airport data...")
    try:
        with open(AIRPORTS_DATA_PATH, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                try:
                    airport_id = row[0]
                    if airport_id == '\\N':
                        continue

                    airports[airport_id] = {
                        "name": row[1],
                        "city": row[2],
                        "country": row[3],
                        "iata": row[4],
                        "icao": row[5],
                        "lat": float(row[6]),
                        "lon": float(row[7]),
                    }
                except (IndexError, ValueError):
                    pass
    except FileNotFoundError:
        print(f"FATAL ERROR: Airport data file not found at {AIRPORTS_DATA_PATH}")
        return None, None
    print(f"-> Loaded {len(airports)} airports successfully.")

    print("\nLoading route data and calculating distances...")
    try:
        with open(ROUTES_DATA_PATH, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                try:
                    source_airport_id = row[3]
                    dest_airport_id = row[5]

                    if source_airport_id in airports and dest_airport_id in airports:
                        source_airport = airports[source_airport_id]
                        dest_airport = airports[dest_airport_id]

                        distance = calculate_distance(
                            source_airport['lat'], source_airport['lon'],
                            dest_airport['lat'], dest_airport['lon']
                        )

                        routes.append({
                            "source_id": source_airport_id,
                            "dest_id": dest_airport_id,
                            "distance": distance,
                            "avg_delay": 0, 
                            "cost": 0 
                        })

                except (IndexError, ValueError):
                    pass
    except FileNotFoundError:
        print(f"FATAL ERROR: Route data file not found at {ROUTES_DATA_PATH}")
        return None, None
        
    print(f"-> Loaded {len(routes)} valid routes successfully.")
    return airports, routes

if __name__ == '__main__':
    print("--- Testing data_loader.py ---")
    loaded_airports, loaded_routes = load_data()
    
    if loaded_airports and loaded_routes:
        print("\n--- Sample Data ---")
        sample_airport_id = '507'
        if sample_airport_id in loaded_airports:
            print(f"Sample Airport (ID {sample_airport_id}): {loaded_airports[sample_airport_id]}")

        print(f"Sample Route: {loaded_routes[0]}")
        print("\n--> Data loader test successful!")
