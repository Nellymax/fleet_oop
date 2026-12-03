"""Incidents, Fuel and Audit - MILESTONE 5: Testing, Data Integrity and Presentation"""

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "See the module docstring at the top of this file"

class Incident:
    """Enforces: no negative values, Severe/Fatal need description,
    fatalities > 0 means it must be Fatal."""

    def __init__(self, trip_id, severity, injuries=0, fatalities=0, description=""):
        if injuries < 0:
            raise ValueError("injuries cannot be negative")
        if fatalities < 0:
            raise ValueError("fatalities cannot be negative")
        if severity in ("Severe", "Fatal") and not description:
            raise ValueError("Severe/Fatal incidents need a description")
        if fatalities > 0 and severity != "Fatal":
            raise ValueError("fatalities > 0 means incident must be Fatal")
        if severity == "Fatal" and fatalities == 0:
            raise ValueError("Fatal incident must have fatalities > 0")
        self.trip_id = trip_id
        self.severity = severity
        self.injuries = injuries
        self.fatalities = fatalities
        self.description = description

class Vehicle:
    """Odometer readings never go down. No illegal state changes."""

    def __init__(self, plate, odometer=0):
        if odometer < 0:
            raise ValueError("odometer cannot be negative")
        self.plate = plate
        self.odometer = odometer

    def update_odometer(self, new_reading):
        if new_reading < self.odometer:
            raise ValueError("odometer can never go down")
        self.odometer = new_reading
        return self.odometer

class AuditLog:
    """Append-only: no edit, no delete."""

    def __init__(self):
        self._entries = []

    def add(self, entry):
        # No duplicates where rules forbid them
        if entry in self._entries:
            raise ValueError("duplicate entry not allowed")
        self._entries.append(entry)
        return entry

    def entries(self):
        # Return a copy, so caller cannot edit/delete the real log
        return list(self._entries)

def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}"""
    try:
        # Valid cases pass
        Incident("T1", "Minor")
        Incident("T2", "Severe", injuries=2, description="Crash")
        Incident("T3", "Fatal", injuries=1, fatalities=1, description="Fatal crash")
        v = Vehicle("UAX123", 1000)
        v.update_odometer(1200)
        log = AuditLog()
        log.add("T1 logged")

        # Tests that try to break each rule - all must be rejected
        tests = [
            lambda: Incident("X", "Minor", injuries=-1),
            lambda: Incident("X", "Minor", fatalities=-1),
            lambda: Incident("X", "Severe", description=""),
            lambda: Incident("X", "Fatal", description=""),
            lambda: Incident("X", "Severe", fatalities=1, description="Bad"),
            lambda: Incident("X", "Fatal", fatalities=0, description="Bad"),
            lambda: Vehicle("UAX", -5),
            lambda: v.update_odometer(1100),
            lambda: log.add("T1 logged"),
        ]
        for t in tests:
            try:
                t()
                return {"status": "FAIL", "message": "A bad rule was NOT rejected"}
            except ValueError:
                pass

        # Audit log cannot be edited from outside
        outside = log.entries()
        outside.clear()
        assert len(log.entries()) == 1

        return {"status": "PASS", "message": "M5 works: all integrity rules enforced, bad data rejected, audit log append-only"}
    except Exception as e:
        return {"status": "FAIL", "message": str(e)}
