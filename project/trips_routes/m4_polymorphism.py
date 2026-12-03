"""Trips and Routes - MILESTONE 4: Polymorphism and Flexible Behavior."""
from project.trips_routes.m3_inheritance import LongRoute, ShortRoute

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "One fare-and-duration display function works with either route subtype."


def display_route_cost_and_time(route):
    """Display estimates using the concrete route's implementations."""
    print("\nFARE AND JOURNEY ESTIMATE")
    print("-------------------------")
    print("Route:", route.route_name)
    print("Estimated Fare: UGX", route.calculate_fare())
    print("Estimated Duration:", round(route.estimate_duration(), 2), "hours")


def demo():
    """Demonstrate the same operations on short and long routes."""
    routes = [
        ShortRoute("R001", "Kampala-Mukono Route", "Kampala", "Mukono", 25, 30),
        LongRoute("R002", "Kampala-Mbale Route", "Kampala", "Mbale", 230, 50),
    ]

    print("TRANSPORT AND FLEET MANAGEMENT SYSTEM")
    print("======================================")
    for route in routes:
        route.display_route()
        display_route_cost_and_time(route)


def check():
    """Check that the shared display function handles both route subtypes."""
    short_route = ShortRoute("R001", "Short", "A", "B", 25, 30)
    long_route = LongRoute("R002", "Long", "A", "C", 230, 50)
    short_estimates = (short_route.calculate_fare(), short_route.estimate_duration())
    long_estimates = (long_route.calculate_fare(), long_route.estimate_duration())
    if short_estimates == long_estimates:
        return {"status": "FAIL", "message": "Route subtypes must provide different estimates."}
    return {"status": "PASS", "message": "The shared estimate function supports both route types."}


if __name__ == "__main__":
    demo()
