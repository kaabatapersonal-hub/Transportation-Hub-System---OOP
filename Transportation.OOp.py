
#   TRANSPORTATION SYSTEM
"""
Transportation Hub Management system - OOP Demonstration
This module models a transportation hub that manges different transport types like buses,
trains and airplanes. It handles routes, passengers, and bookings.
it also includes a dynamic pricing function to adjust fares based on distances and demand.

Key Features
Add and manage transports like bus,train and airplane
Add and view routes
Register passengers and view their bookings
Calculate dynamic transport prices
"""

class Transport:
    """Base class for all transport types."""

    def __init__(self, identifier, capacity, fuel_type, driver):
        self.identifier = identifier
        self.capacity = capacity
        self.fuel_type = fuel_type
        self.driver = driver

    def __str__(self):
        return f"{self.identifier} | {self.capacity} seats | {self.fuel_type} | Driver: {self.driver}"


class Bus(Transport):
    """Represents a bus with route type, stops, and fare."""

    def __init__(self, identifier, capacity, fuel_type, driver, route_type, stops, fare):
        super().__init__(identifier, capacity, fuel_type, driver)
        self.route_type = route_type
        self.stops = stops
        self.fare = fare

    def __str__(self):
        return f"BUS {super().__str__()} | {self.route_type} | Stops: {', '.join(self.stops)} | Fare: GHS {self.fare}"


class Train(Transport):
    """Represents a train with number of coaches and engines."""

    def __init__(self, identifier, capacity, fuel_type, driver, train_type, coaches, engines):
        super().__init__(identifier, capacity, fuel_type, driver)
        self.train_type = train_type
        self.coaches = coaches
        self.engines = engines

    def __str__(self):
        return f"TRAIN {super().__str__()} | {self.train_type} | Coaches: {self.coaches} | Engines: {self.engines}"

class Airplane(Transport):
    """Represents an airplane with model, flight code, and gates."""

    def __init__(self, identifier, capacity, fuel_type, driver, model, flight_code, departure_gate, arrival_gate):
        super().__init__(identifier, capacity, fuel_type, driver)
        self.model = model
        self.flight_code = flight_code
        self.departure_gate = departure_gate
        self.arrival_gate = arrival_gate

    def __str__(self):
        return f"AIRPLANE {super().__str__()} | {self.model} | {self.flight_code} | {self.departure_gate} → {self.arrival_gate}"


class Route:
    """Represents a travel route between two locations."""

    def __init__(self, start, destination, distance, duration):
        self.start = start
        self.destination = destination
        self.distance = distance
        self.duration = duration

    def __str__(self):
        return f"{self.start} → {self.destination} | {self.distance}km | {self.duration}hrs"


class Passenger:
    """A passenger who can book transport trips."""

    def __init__(self, name):
        self.name = name
        self.booking_history = []

    def book_trip(self, transport, route):
        """Book a trip and store it in the travel history."""
        self.booking_history.append({
            "transport": transport.identifier,
            "route": f"{route.start} → {route.destination}"
        })

class TransportationHub:
    """A central system for managing transports, routes, and passenger bookings."""

    def __init__(self):
        """Initialize lists to store transports, routes, and passengers."""
        self.transports = []
        self.routes = []
        self.passengers = []

    def add_transport(self, transport):
        """Add a transport object (Bus, Train, Airplane) to the hub."""
        self.transports.append(transport)

    def add_route(self, route):
        """Add a travel route to the hub."""
        self.routes.append(route)

    def add_passenger(self, passenger):
        """Register a passenger in the system."""
        self.passengers.append(passenger)

    def view_schedules(self):
        """Print transport schedules."""
        for t in self.transports:
            print(t)

    def view_routes(self):
        """Print a list of available routes."""
        for r in self.routes:
            print(r)

    def view_passenger_bookings(self):
        """Display booking history for all passengers."""
        for p in self.passengers:
            print(f"\nBookings for {p.name}:")
            for b in p.booking_history:
                print(f" - {b['transport']} | {b['route']}")



#   DYNAMIC PRICING

def calculate_dynamic_price(base_price, distance, demand_level):
    """
    Calculate travel price based on distance and market demand.

    demand_level -> 'low', 'medium', 'high'
    Returns: formatted price string
    """
    multiplier = {
        'low': 1.0,
        'medium': 1.2,
        'high': 1.5
    }.get(demand_level, 1.0)

    final_price = base_price * multiplier + (distance * 0.2)
    return f"Final Price: GHS {final_price:.2f}"

if __name__ == "__main__":
    # Create hub
    hub = TransportationHub()

    # Add routes
    route1 = Route("Accra", "Kumasi", 250, 5)
    route2 = Route("Tamale", "Wa", 180, 3)
    hub.add_route(route1)
    hub.add_route(route2)

    # Add transports
    bus1 = Bus("B001", 40, "Diesel", "Mr. Joe", "Intercity", ["Accra", "Nkawkaw", "Kumasi"], 70)
    train1 = Train("T002", 300, "Electric", "Mrs. Mensah", "Passenger", 10, 2)
    airplane1 = Airplane("A003", 180, "Jet-A", "Capt. Fiifi", "Boeing 737", "GH101", "Gate A1", "Gate B3")

    hub.add_transport(bus1)
    hub.add_transport(train1)
    hub.add_transport(airplane1)

    # Add passenger and book trips
    passenger1 = Passenger("Ama Serwaa")
    passenger1.book_trip(bus1, route1)
    passenger1.book_trip(airplane1, route2)
    hub.add_passenger(passenger1)

    # Output
    print("\n--- Transport Schedules ---")
    hub.view_schedules()

    print("\n--- Available Routes ---")
    hub.view_routes()

    print("\n--- Passenger Bookings ---")
    hub.view_passenger_bookings()

    print("\n--- Dynamic Price Estimate ---")
    print(calculate_dynamic_price(50, 250, 'high'))