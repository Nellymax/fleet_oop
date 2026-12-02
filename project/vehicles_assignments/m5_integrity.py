"""Testing, Data Integrity and Presentation - Vehicles and Assignments."""
from datetime import date
from .m2_encapsulation import Fleet
from .m3_inheritance import DieselVehicle

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "See the module docstring at the top of this file."

PRESENTATION_NOTES = """
1. Fleet aggregates vehicles and vehicle assignments refer to a driver_id only.
2. Encapsulation protects vehicle state; inheritance separates fuel types.
3. Polymorphism lets Fleet estimate mixed vehicles and a new subtype can be added.
4. Live demo: python main.py --module vehicles_assignments -v
"""


def check():
    fleet = Fleet()
    vehicle = DieselVehicle(1, "UAA 501A", "Isuzu", "Coach", 2020, 45)
    fleet.add_vehicle(vehicle)

    try:
        fleet.add_vehicle(DieselVehicle(2, "uaa 501a", "Toyota", "Coaster", 2021, 30))
        return {"status": "FAIL", "message": "duplicate plate number was accepted"}
    except ValueError:
        pass

    fleet.assign(1, 10, date(2026, 1, 1), date(2026, 1, 10))
    try:
        fleet.assign(1, 11, date(2026, 1, 5), date(2026, 1, 8))
        return {"status": "FAIL", "message": "overlapping assignment was accepted"}
    except ValueError:
        pass

    vehicle.change_status("Under Maintenance")
    try:
        fleet.assign(1, 12, date(2026, 2, 1))
        return {"status": "FAIL", "message": "maintenance vehicle was assigned"}
    except ValueError:
        pass

    vehicle.change_status("Retired")
    try:
        vehicle.change_status("Available")
        return {"status": "FAIL", "message": "retired vehicle changed status"}
    except ValueError:
        pass

    return {"status": "PASS", "message": "Uniqueness, overlap, and status rules pass."}