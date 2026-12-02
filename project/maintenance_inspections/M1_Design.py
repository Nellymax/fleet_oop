"""Maintenance and Inspections - MILESTONE 1: Object-Oriented Design & UML Modelling

ARCHITECTURAL NOTES (Financial SACCO Branch & Infrastructure Maintenance):
1. Inheritance: MaintenanceJob is the base class for RoutineService, Repair, and
   EmergencyRepair because all maintenance tasks share asset_id, technician_id,
   dates, and base cost while differing in priority and cost rules.
2. Association: MaintenanceJob and Inspection reference external entities via plain IDs
   (asset_id, technician_id, inspector_id) to keep this module completely decoupled
   from Asset Registry and HR modules.
3. Aggregation: MaintenanceQueue holds a collection of MaintenanceJob instances
   to schedule and dispatch branch maintenance tasks.
"""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "Architectural class blueprint for SACCO branch, IT, and security maintenance."

DESIGN = {
    "MaintenanceJob": "Base class storing shared attributes (asset_id, technician_id, dates, base cost) for SACCO assets.",
    "RoutineService": "Subclass of MaintenanceJob for scheduled servicing (e.g., generator servicing, server updates, AC cleaning).",
    "Repair": "Subclass of MaintenanceJob for standard non-urgent fixes (e.g., faulty teller printer, office lighting).",
    "EmergencyRepair": "Subclass of MaintenanceJob for critical outages (e.g., core banking server down, vault lock fault, offline ATM).",
    "Inspection": "Standalone class recording safety, fire, and compliance audits (Pass, Fail, Conditional) on SACCO branch assets.",
    "MaintenanceQueue": "Aggregator class that prioritizes and budgets mixed maintenance jobs across SACCO branches.",
}


def check():
    """Verify that the DESIGN dictionary contains the core SACCO maintenance classes."""
    required = {"MaintenanceJob", "RoutineService", "Repair", "EmergencyRepair", "Inspection"}
    if not DESIGN:
        return {"status": "FAIL", "message": "DESIGN dictionary is empty."}
    if not required.issubset(DESIGN.keys()):
        missing = required - set(DESIGN.keys())
        return {"status": "FAIL", "message": f"Missing required classes: {missing}"}
    return {"status": "PASS", "message": f"{len(DESIGN)} classes planned for SACCO Maintenance & Inspections."}
