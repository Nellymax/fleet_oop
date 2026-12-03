
from datetime import datetime

#encapsulation demonstration part 1
class Route:
    def __init__(self, name, origin, destination, distance_km):
        if not name or not origin or not destination:
            raise ValueError("Route details cannot be empty")

        if distance_km <= 0:
            raise ValueError("Distance must be greater than zero")

        self._name = name
        self._origin = origin
        self._destination = destination
        self._distance_km = distance_km

    @property
    def name(self):
        return self._name

    @property
    def origin(self):
        return self._origin

    @property
    def destination(self):
        return self._destination

    @property
    def distance_km(self):
        return self._distance_km

    def estimated_duration(self):
        return self._distance_km / 50

    def fare_estimate(self):
        return self._distance_km * 1500


class Trip:
    def __init__(
        self,
        trip_id,
        assignment_id,
        passenger_count,
        route
    ):
        if passenger_count < 0:
            raise ValueError("Passenger count cannot be negative")

        self.trip_id = trip_id
        self.assignment_id = assignment_id
        self.route = route
        self._passenger_count = passenger_count
        self._status = "Scheduled"
        self._actual_start = None
        self._actual_end = None

    @property
    def passenger_count(self):
        return self._passenger_count

    @passenger_count.setter
    def passenger_count(self, value):
        if value < 0:
            raise ValueError("Passenger count cannot be negative")
        self._passenger_count = value

    @property
    def status(self):
        return self._status

    @property
    def actual_start(self):
        return self._actual_start

    @property
    def actual_end(self):
        return self._actual_end

    def start_trip(self):
        self._actual_start = datetime.now()
        self._status = "In Progress"

    def complete_trip(self):
        if self._actual_start is None:
            raise ValueError("Trip must start before completion")

        self._actual_end = datetime.now()
        self._status = "Completed"

    def cancel_trip(self):
        self._status = "Cancelled"


from project.trips_routes.m2_encapsulation import Route

#inheritance demonstration
class ShortRoute(Route):
    def estimated_duration(self):
        return self.distance_km / 40

    def fare_estimate(self):
        return self.distance_km * 2000


class LongRoute(Route):
    def estimated_duration(self):
        return self.distance_km / 60

    def fare_estimate(self):
        return self.distance_km * 1200


from project.trips_routes.m3_inheritance import ShortRoute, LongRoute

#polymorphism demonstration
def demo():
    routes = [
        ShortRoute("Campus Route", "Mukono", "Kampala", 30),
        LongRoute("Highway Route", "Kampala", "Mbale", 230)
    ]

    for route in routes:
        print("Route:", route.name)
        print("Estimated Duration:", route.estimated_duration(), "hours")
        print("Estimated Fare: UGX", route.fare_estimate())
        print("------------------------")


if __name__ == "__main__":
    demo()
