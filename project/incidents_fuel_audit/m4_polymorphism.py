"""Incidents, Fuel and Audit - MILESTONE 4: Polymorphism and Flexible Behavior"""

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "See the module docstring at the top of this file"

class Incident:
    def __init__(self, trip_id, description=""):
        self.trip_id = trip_id
        self.description = description

    def describe(self):
        return f"{self.trip_id}: {self.description}"

    def report_line(self):
        return f"{self.trip_id} - incident logged"

    def requires_vehicle_grounding(self):
        return False

class MinorIncident(Incident):
    def report_line(self):
        return f"{self.trip_id} - MINOR: log only, vehicle can continue"

    def requires_vehicle_grounding(self):
        return False

class SevereIncident(Incident):
    def report_line(self):
        return f"{self.trip_id} - SEVERE: report to manager, inspect vehicle"

    def requires_vehicle_grounding(self):
        return True

class FatalIncident(Incident):
    def report_line(self):
        return f"{self.trip_id} - FATAL: report to police + management, ground vehicle"

    def requires_vehicle_grounding(self):
        return True

class AuditLog:
    def __init__(self):
        self.entries = []

    def record(self, obj):
        self.entries.append(obj.describe())
        return obj.describe()

def demo():
    items = [
        MinorIncident("T1", "Scratch"),
        SevereIncident("T2", "Crash with injuries"),
        FatalIncident("T3", "Fatal crash"),
    ]
    lines = []
    for item in items:
        lines.append(item.report_line())
        lines.append(f"Ground vehicle? {item.requires_vehicle_grounding()}")
    return lines

def check():
    try:
        items = [MinorIncident("T1", "Scratch"),
                 SevereIncident("T2", "Crash"),
                 FatalIncident("T3", "Fatal")]
        assert "MINOR" in items[0].report_line()
        assert "SEVERE" in items[1].report_line()
        assert "FATAL" in items[2].report_line()
        assert items[0].requires_vehicle_grounding() is False
        assert items[1].requires_vehicle_grounding() is True
        assert items[2].requires_vehicle_grounding() is True
        log = AuditLog()
        log.record(items[0])
        class FuelNote:
            def describe(self):
                return "Fuel note"
        log.record(FuelNote())
        assert len(log.entries) == 2
        assert len(demo()) == 6
        return {"status": "PASS", "message": "M4 works: same method, different behaviour per subclass + duck typing"}
    except Exception as e:
        return {"status": "FAIL", "message": str(e)}
