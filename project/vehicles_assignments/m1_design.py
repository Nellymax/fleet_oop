"""Vehicles and Assignments - MILESTONE 1: Object-Oriented Design & UML Modelling

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Identify the main classes, their attributes, methods and relationships for THIS module.
  2. Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
  3. Explain, in docs/vehicles_assignments.md, why you chose each relationship type.
  4. Record your class list in the DESIGN dictionary below so main.py can see it.

HINTS FOR THIS MODULE
  Candidate classes: Vehicle (base), DieselVehicle, PetrolVehicle,
  VehicleAssignment, Fleet (registry). Relationships: Fleet 1 o-- 0..*
  Vehicle (aggregation); Vehicle 1 -- 0..* VehicleAssignment (association).
  Refer to drivers by driver_id only.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.vehicles_assignments as m; print(m.run_all())"
"""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "See the module docstring at the top of this file."

# TODO: fill this in with your real class plan (class name -> short purpose).
DESIGN = {
    "Vehicle": "base fleet vehicle",
    "DieselVehicle": "diesel-powered vehicle",
    "PetrolVehicle": "petrol-powered vehicle",
    "VehicleAssignment": "driver and date range assigned to a vehicle",
    "Fleet": "in-memory registry of vehicles and assignments",
}


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}.

    TODO: replace the body with real checks for this milestone. Keep returning
    "TODO" until your work is finished, then return "PASS" when every
    assertion holds (or "FAIL" with a message explaining what broke).
    """
    if not DESIGN:
        return {"status": "TODO", "message": "Fill the DESIGN dictionary with your classes."}
    return {"status": "PASS", "message": f"{len(DESIGN)} classes planned."}
