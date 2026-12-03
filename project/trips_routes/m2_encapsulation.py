"""Trips and Routes - MILESTONE 2: Encapsulation and Abstraction."""
from abc import ABC, abstractmethod


def _require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} cannot be empty.")


class Route(ABC):
    """Abstract route whose details are exposed through read-only properties."""

    def __init__(self, route_id, route_name, origin, destination, distance_km, capacity):
        for value, label in (
            (route_id, "Route ID"),
            (route_name, "Route name"),
            (origin, "Origin"),
            (destination, "Destination"),
        ):
            _require_text(value, label)
        if not isinstance(distance_km, (int, float)) or isinstance(distance_km, bool) or distance_km <= 0:
            raise ValueError("Distance must be greater than zero.")
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Capacity must be a positive whole number.")

        self.__route_id = route_id
        self.__route_name = route_name
        self.__origin = origin
        self.__destination = destination
        self.__distance_km = distance_km
        self.__capacity = capacity

    @property
    def route_id(self):
        return self.__route_id

    @property
    def route_name(self):
        return self.__route_name

    @property
    def origin(self):
        return self.__origin

    @property
    def destination(self):
        return self.__destination

    @property
    def distance_km(self):
        return self.__distance_km

    @property
    def capacity(self):
        return self.__capacity

    @property
    def route_description(self):
        return f"{self.__origin} to {self.__destination}"

    @abstractmethod
    def calculate_fare(self):
        """Return the route fare in UGX."""
        raise NotImplementedError

    @abstractmethod
    def estimate_duration(self):
        """Return estimated journey duration in hours."""
        raise NotImplementedError

    def display_route(self):
        print("\nROUTE DETAILS")
        print("-------------------------")
        print("Route ID:", self.route_id)
        print("Route Name:", self.route_name)
        print("Journey:", self.route_description)
        print("Distance:", self.distance_km, "km")
        print("Passenger Capacity:", self.capacity)


class Trip:
    """A trip associated with a route and an assignment identifier."""

    def __init__(self, trip_id, assignment_id, route, passenger_count):
        _require_text(trip_id, "Trip ID")
        _require_text(assignment_id, "Assignment ID")
        if not isinstance(route, Route):
            raise ValueError("Trip route must be a Route.")
        if not isinstance(passenger_count, int) or isinstance(passenger_count, bool) or passenger_count <= 0:
            raise ValueError("Passenger count must be a positive whole number.")
        if passenger_count > route.capacity:
            raise ValueError("Passenger count exceeds route capacity.")

        self.__trip_id = trip_id
        self.__assignment_id = assignment_id
        self.__route = route
        self.__passenger_count = passenger_count
        self.__status = "Scheduled"

    @property
    def trip_id(self):
        return self.__trip_id

    @property
    def assignment_id(self):
        return self.__assignment_id

    @property
    def route(self):
        return self.__route

    @property
    def passenger_count(self):
        return self.__passenger_count

    @property
    def status(self):
        return self.__status

    def start_trip(self):
        if self.__status != "Scheduled":
            raise ValueError("Only scheduled trips can be started.")
        self.__status = "In Progress"
        print("Trip started successfully.")

    def complete_trip(self):
        if self.__status != "In Progress":
            raise ValueError("Start the trip before completing it.")
        self.__status = "Completed"
        print("Trip completed successfully.")

    def cancel_trip(self):
        if self.__status not in ("Scheduled", "In Progress"):
            raise ValueError("This trip cannot be cancelled.")
        self.__status = "Cancelled"
        print("Trip cancelled successfully.")

    def display_trip(self):
        print("\nTRIP DETAILS")
        print("-------------------------")
        print("Trip ID:", self.trip_id)
        print("Assignment ID:", self.assignment_id)
        print("Route:", self.route.route_description)
        print("Passengers:", self.passenger_count)
        print("Status:", self.status)


TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "Route and Trip keep state private and expose validated, read-only properties."


def check():
    """Check that the route contract remains abstract and state is encapsulated."""
    if not Route.__abstractmethods__ == frozenset({"calculate_fare", "estimate_duration"}):
        return {"status": "FAIL", "message": "Route must require fare and duration implementations."}
    if not all(hasattr(Trip, name) for name in ("start_trip", "complete_trip", "cancel_trip")):
        return {"status": "FAIL", "message": "Trip state operations are incomplete."}
    return {"status": "PASS", "message": "Route abstraction and encapsulated trip operations are available."}
