from data_loader import load_data
from graph import FlightNetwork

def main():
    print("Initializing GlobalAir Logistics System...")
    all_airports, all_routes = load_data()

    if not all_airports or not all_routes:
        print("Application failed to initialize. Exiting.")
        return

    flight_network = FlightNetwork(all_airports, all_routes)
    print("\nSystem ready. Welcome to GlobalAir!")
    print("You can type 'exit' at any time to quit.")

    while True:
        try:
            print("\n-----------------------------------------")
            start_city = input("Enter your starting city or airport code (e.g., Chennai or MAA): ")
            if start_city.lower() == 'exit':
                break

            end_city = input("Enter your destination city or airport code (e.g., San Francisco or SFO): ")
            if end_city.lower() == 'exit':
                break

            print(f"\nSearching for the shortest route from '{start_city}' to '{end_city}'...")
            path_ids, total_distance = flight_network.find_shortest_path(start_city, end_city)

            if path_ids:
                print(f"\n-> Route Found! Total Distance: {total_distance:.2f} km")
                print("   Path:")
                for i, airport_id in enumerate(path_ids):
                    info = flight_network.get_airport_info(airport_id)
                    print(f"     {i+1}. {info['name']} ({info['iata']})")
                    print(f"        Location: {info['city']}, {info['country']}")
                    if i < len(path_ids) - 1:
                        print("        ↓") 
            else:
                print(f"\n-> No route could be found between '{start_city}' and '{end_city}'.")
                print("   Please check the names or try different airports.")

        except (KeyboardInterrupt, EOFError):
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    print("\nThank you for using GlobalAir. Goodbye!")


if __name__ == '__main__':
    main()
