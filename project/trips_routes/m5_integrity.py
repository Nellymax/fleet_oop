"""Trips and Routes - MILESTONE 5: Testing, Data Integrity and Presentation."""
from project.trips_routes.m2_encapsulation import Route, Trip
from project.trips_routes.m3_inheritance import LongRoute, ShortRoute

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "Trip creation validates passenger capacity and trip operations enforce legal state transitions."


def check():
    """Exercise key integrity rules without relying on the pytest suite."""
    route = ShortRoute("R001", "Town Route", "Town A", "Town B", 25, 30)

    for passenger_count in (0, -1, 31):
        try:
            Trip("T001", "A001", route, passenger_count)
        except ValueError:
            continue
        return {
            "status": "FAIL",
            "message": f"Invalid passenger count {passenger_count} was accepted.",
        }

    trip = Trip("T002", "A002", route, 20)
    try:
        trip.complete_trip()
    except ValueError:
        pass
    else:
        return {"status": "FAIL", "message": "An unstarted trip was completed."}

    trip.start_trip()
    trip.complete_trip()
    try:
        trip.cancel_trip()
    except ValueError:
        pass
    else:
        return {"status": "FAIL", "message": "A completed trip was cancelled."}

    if trip.status != "Completed":
        return {"status": "FAIL", "message": "Trip state did not reach Completed."}

    try:
        Route("R003", "Invalid", "A", "B", 10, 10)
    except TypeError:
        pass
    else:
        return {"status": "FAIL", "message": "The abstract Route class was instantiable."}

    return {"status": "PASS", "message": "Capacity, abstractness, and trip-state integrity checks passed."}
