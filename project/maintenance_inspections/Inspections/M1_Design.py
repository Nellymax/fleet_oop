"""Maintenance and Inspections - MILESTONE 1: Object-Oriented Design & UML Modelling

ARCHITECTURAL NOTES (Fleet Vehicle Maintenance):
1. Inheritance: MaintenanceJob is the base class for RoutineService, Repair, and
   EmergencyRepair because all maintenance tasks share vehicle_id, technician_id,
   dates, and base cost while differing in priority and cost rules.
2. Association: MaintenanceJob and Inspection reference external entities via plain IDs
   (vehicle_id, technician_id, inspector_id) to keep this module decoupled from
   the fleet registry and staff modules.
3. Aggregation: MaintenanceQueue holds a collection of MaintenanceJob instances
   to schedule and dispatch maintenance across the fleet.
"""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "Architectural class blueprint for fleet vehicle maintenance and inspections."

DESIGN = {
    "MaintenanceJob": "Base class storing shared attributes (vehicle_id, technician_id, dates, base cost) for fleet vehicles.",
    "RoutineService": "Subclass of MaintenanceJob for scheduled servicing (e.g., oil changes, tire rotations, and brake checks).",
    "Repair": "Subclass of MaintenanceJob for standard vehicle repairs (e.g., engine, transmission, or electrical faults).",
    "EmergencyRepair": "Subclass of MaintenanceJob for urgent roadside breakdowns and safety-critical vehicle failures.",
    "Inspection": "Standalone class recording roadworthiness, safety, and compliance inspections (Pass, Fail, Conditional) for vehicles.",
    "MaintenanceQueue": "Aggregator class that prioritizes and budgets maintenance jobs across the fleet.",
}


def check():
    """Verify that the DESIGN dictionary contains the core fleet maintenance classes."""
    required = {"MaintenanceJob", "RoutineService", "Repair", "EmergencyRepair", "Inspection"}
    if not DESIGN:
        return {"status": "FAIL", "message": "DESIGN dictionary is empty."}
    if not required.issubset(DESIGN.keys()):
        missing = required - set(DESIGN.keys())
        return {"status": "FAIL", "message": f"Missing required classes: {missing}"}
    return {"status": "PASS", "message": f"{len(DESIGN)} classes planned for Fleet Maintenance & Inspections."}
