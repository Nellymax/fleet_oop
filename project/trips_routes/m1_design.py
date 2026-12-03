"""Trips and Routes - MILESTONE 1: Object-Oriented Design & UML Modelling."""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "Route is specialized by ShortRoute and LongRoute; Trip is associated with a Route."

DESIGN = {
    "Route": "Abstract route data and the fare and duration interface.",
    "ShortRoute": "Route specialization with short-route fare and speed rules.",
    "LongRoute": "Route specialization with long-route fare and speed rules.",
    "Trip": "A passenger trip associated with a route and its assignment identifier.",
}


def check():
    """Report the classes and relationships in this module's design."""
    required = {"Route", "ShortRoute", "LongRoute", "Trip"}
    if set(DESIGN) != required:
        return {"status": "FAIL", "message": "The design must include all four domain classes."}
    return {
        "status": "PASS",
        "message": "Four classes planned; route inheritance and Trip-to-Route association are defined.",
    }
