"""Trips and Routes - MILESTONE 3: Inheritance and Code Reusability."""
from project.trips_routes.m2_encapsulation import Route


class ShortRoute(Route):
    """Route priced for shorter journeys, using a lower-speed estimate."""

    def calculate_fare(self):
        return 5000 + (self.distance_km * 500)

    def estimate_duration(self):
        return self.distance_km / 40


class LongRoute(Route):
    """Route priced for longer journeys, using a higher-speed estimate."""

    def calculate_fare(self):
        return 10000 + (self.distance_km * 700)

    def estimate_duration(self):
        return self.distance_km / 70


TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "ShortRoute and LongRoute reuse Route's validated fields and specialize fare and duration."


def check():
    """Verify both route types implement the abstract Route contract."""
    for route_type in (ShortRoute, LongRoute):
        if not issubclass(route_type, Route) or route_type.__abstractmethods__:
            return {"status": "FAIL", "message": f"{route_type.__name__} does not implement Route."}
    return {"status": "PASS", "message": "Both specialized route classes inherit and implement Route."}
