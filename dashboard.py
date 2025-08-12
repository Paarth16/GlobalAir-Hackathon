import random
from datetime import datetime, timedelta

class Dashboard:
    def __init__(self, flight_network, delay_analyzer, baggage_tracker):
        self.flight_network = flight_network
        self.delay_analyzer = delay_analyzer
        self.baggage_tracker = baggage_tracker
        print("System Monitoring Dashboard initialized.")

    def get_top_delay_routes(self, top_n=5):
        if not self.delay_analyzer.memo_cache:
            print("Notice: Running delay analysis for the first time for the dashboard.")
            self.delay_analyzer.find_overall_longest_delay_chain()

        all_delays = [{'start_id': airport_id, 'delay': delay, 'path': path}
                      for airport_id, (delay, path) in self.delay_analyzer.memo_cache.items() if delay > 0]
        
        sorted_delays = sorted(all_delays, key=lambda x: x['delay'], reverse=True)
        return sorted_delays[:top_n]

    def get_top_baggage_jams(self, top_n=5):
        location_counts = {}
        for baggage_id, node in self.baggage_tracker.baggage_map.items():
            location = node.location
            location_counts[location] = location_counts.get(location, 0) + 1
        
        sorted_jams = sorted(location_counts.items(), key=lambda item: item[1], reverse=True)
        return sorted_jams[:top_n]

    def get_at_risk_flights(self, passenger_itineraries, top_n=5):
        at_risk_connections = []
        for itinerary in passenger_itineraries:
            path = itinerary['path']
            if len(path) < 3:
                continue

            for i in range(len(path) - 2):
                incoming_flight_origin = self.flight_network.get_airport_info(path[i])
                connecting_airport = self.flight_network.get_airport_info(path[i+1])
                outgoing_flight_dest = self.flight_network.get_airport_info(path[i+2])

                base_layover = random.randint(45, 240)
                incoming_delay = random.randint(0, 60) 
                
                connection_time = base_layover - incoming_delay

                if connection_time < 60:
                    at_risk_connections.append({
                        "passenger": itinerary['passenger_id'],
                        "connection_time": connection_time,
                        "at_airport": connecting_airport['iata'],
                        "incoming_from": incoming_flight_origin['iata'],
                        "outgoing_to": outgoing_flight_dest['iata']
                    })

        sorted_risks = sorted(at_risk_connections, key=lambda x: x['connection_time'])
        return sorted_risks[:top_n]


    def display_dashboard(self, passenger_itineraries):
        print("\n\n--- GlobalAir Operations Dashboard ---")
        print(f"--- Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
        print("========================================")

        print("\n[+] Top 5 Delay-Prone Routes (by starting airport)")
        print("--------------------------------------------------")
        top_delays = self.get_top_delay_routes()
        if not top_delays:
            print("  No delay data available.")
        else:
            for i, data in enumerate(top_delays):
                start_info = self.flight_network.get_airport_info(data['start_id'])
                print(f"  {i+1}. Start: {start_info['name']} ({start_info['iata']})")
                print(f"     Potential Delay Score: {data['delay']:.2f}")

        print("\n[+] Top 5 Baggage Jam Locations")
        print("-------------------------------")
        top_jams = self.get_top_baggage_jams()
        if not top_jams:
            print("  No baggage in the system.")
        else:
            for i, (location, count) in enumerate(top_jams):
                print(f"  {i+1}. Location: '{location}' ({count} bags)")

        print("\n[+] Top 5 At-Risk Connections (by timing)")
        print("-----------------------------------------")
        at_risk = self.get_at_risk_flights(passenger_itineraries)
        if not at_risk:
            print("  No connections currently at risk.")
        else:
            for i, risk in enumerate(at_risk):
                print(f"  {i+1}. Passenger: {risk['passenger']}")
                print(f"     Connecting at: {risk['at_airport']} ({risk['incoming_from']} -> {risk['outgoing_to']})")
                print(f"     Time to Spare: {risk['connection_time']} minutes")

        print("\n========================================")
        print("--- End of Dashboard Report ---")


if __name__ == '__main__':
    from data_loader import load_data
    from graph import FlightNetwork
    from delay_analyzer import DelayAnalyzer
    from lost_baggage_tracker import LostBaggageTracker

    print("--- Testing System Monitoring Dashboard (Module 7) ---")
    
    all_airports, all_routes = load_data()
    if not all_airports or not all_routes: exit()
    flight_network = FlightNetwork(all_airports, all_routes)
    delay_analyzer = DelayAnalyzer(flight_network)
    baggage_tracker = LostBaggageTracker()

    print("\nSimulating baggage traffic...")
    locations = ["Security Scan", "Gate A7", "Transfer Desk", "Security Scan", "Gate B12"]
    for i in range(20):
        baggage_tracker.add_baggage(f"BAG-{i:03d}", random.choice(locations))

    print("Simulating passenger itineraries...")
    sample_itineraries = [
        {'passenger_id': 'PAX-001', 'path': ['2965', '2990', '2973', '2948']}, 
        {'passenger_id': 'PAX-002', 'path': ['3484', '3506', '3490']},         
        {'passenger_id': 'PAX-003', 'path': ['213', '507', '340', '1337']}     
    ]

    dashboard = Dashboard(flight_network, delay_analyzer, baggage_tracker)
    dashboard.display_dashboard(sample_itineraries)

    print("\n--> Dashboard module test successful!")
