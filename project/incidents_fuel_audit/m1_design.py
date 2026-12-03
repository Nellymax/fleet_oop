"""Incidents, Fuel and Audit - MILESTONE 1: Object-Oriented Design & UML Modelling"""

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "See the module docstring at the top of this file"

DESIGN = {
    "Incident": "Base class: incident_id, vehicle_id, severity, description, status. Methods: close(), summary().",
    "MinorIncident": "Subclass of Incident - Low severity, small damage, no injuries. Inherits from Incident.",
    "SevereIncident": "Subclass of Incident - Severe severity, needs description. Inherits from Incident.",
    "CriticalIncident": "Subclass of Incident - Critical severity, needs description, may be fatal. Inherits from Incident.",
    "FuelRecord": "One fuel filling: vehicle_id, odometer, litres, date. Refers to vehicle by vehicle_id only.",
    "AuditEntry": "One line in audit trail: message + timestamp. Belongs to AuditLog.",
    "AuditLog": "Holds 0..* AuditEntry objects (aggregation). Append-only: add() only, no edit/delete. Method: summary().",
}

def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}"""
    try:
        required = ["Incident", "FuelRecord", "AuditEntry", "AuditLog"]
        for name in required:
            if name not in DESIGN:
                return {"status": "FAIL", "message": f"Missing class in DESIGN: {name}"}
            if len(DESIGN[name].strip()) < 10:
                return {"status": "FAIL", "message": f"Description too short for {name}"}
        has_subclass = any("Subclass" in v for v in DESIGN.values())
        if not has_subclass:
            return {"status": "FAIL", "message": "No severity subclass in DESIGN"}
        return {"status": "PASS", "message": "M1 works: 7 classes designed with inheritance + aggregation"}
    except Exception as e:
        return {"status": "FAIL", "message": str(e)}
