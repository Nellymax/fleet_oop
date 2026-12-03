"""Maintenance and Inspections - MILESTONE 1: Object-Oriented Design & UML Modelling

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Identify the main classes, their attributes, methods and relationships for THIS module.
  2. Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
  3. Explain, in docs/maintenance_inspections.md, why you chose each relationship type.
  4. Record your class list in the DESIGN dictionary below so main.py can see it.

HINTS FOR THIS MODULE
  Candidate classes: MaintenanceJob (base), RoutineService, Repair,
  EmergencyRepair, Inspection. Relationships: MaintenanceJob and Inspection
  each point to a vehicle_id (association); mechanic_id / inspector_id are
  plain ids.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.maintenance_inspections as m; print(m.run_all())"
"""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "See the module docstring at the top of this file."

# TODO: fill this in with your real class plan (class name -> short purpose).
DESIGN = {
    # "ClassName": "what it represents",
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
