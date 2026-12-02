"""Incidents, Fuel and Audit - MILESTONE 3: Inheritance and Code Reusability"""

TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "See the module docstring at the top of this file"

class Incident:
    def __init__(self, trip_id, date, location, injuries=0, fatalities=0, cause=""):
        self.trip_id = trip_id
        self.date = date
        self.location = location
        self.injuries = injuries
        self.fatalities = fatalities
        self.cause = cause

    def summary(self):
        return f"{self.trip_id} | {self.date} | {self.location} | injuries={self.injuries} fatalities={self.fatalities} | {self.cause}"

    def reporting_rule(self):
        return "Log incident in audit log"

    def requires_report(self):
        return False

class MinorIncident(Incident):
    def __init__(self, trip_id, date, location, cause=""):
        super().__init__(trip_id, date, location, injuries=0, fatalities=0, cause=cause)

    def reporting_rule(self):
        return "Log only - no external report needed"

    def requires_report(self):
        return False

class SevereIncident(Incident):
    def __init__(self, trip_id, date, location, injuries, cause=""):
        super().__init__(trip_id, date, location, injuries=injuries, fatalities=0, cause=cause)

    def reporting_rule(self):
        return "Internal report to manager within 24h"

    def requires_report(self):
        return True

class FatalIncident(Incident):
    def __init__(self, trip_id, date, location, injuries, fatalities, cause=""):
        super().__init__(trip_id, date, location, injuries=injuries, fatalities=fatalities, cause=cause)

    def reporting_rule(self):
        return "Immediate report to police + management + audit log"

    def requires_report(self):
        return True

def check():
    try:
        m = MinorIncident("T1", "2026-01-01", "Kampala", cause="Scratch")
        s = SevereIncident("T2", "2026-01-02", "Mukono", injuries=2, cause="Crash")
        f = FatalIncident("T3", "2026-01-03", "Jinja", injuries=3, fatalities=1, cause="Crash")
        assert isinstance(m, Incident) and isinstance(s, Incident) and isinstance(f, Incident)
        assert m.trip_id == "T1" and s.injuries == 2 and f.fatalities == 1
        assert "Kampala" in m.summary()
        assert "Log only" in m.reporting_rule()
        assert "manager" in s.reporting_rule()
        assert "police" in f.reporting_rule()
        assert m.requires_report() is False
        assert s.requires_report() is True
        assert f.requires_report() is True
        return {"status": "PASS", "message": "M3 works: base + 3 subclasses reuse super().__init__ and specialise reporting"}
    except Exception as e:
        return {"status": "FAIL", "message": str(e)}
