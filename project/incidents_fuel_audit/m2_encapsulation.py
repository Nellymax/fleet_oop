"""Incidents, Fuel and Audit - MILESTONE 2: Encapsulation and Abstraction"""

TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "See the module docstring at the top of this file"

class Incident:
    def __init__(self, incident_id, vehicle_id, injuries=0, fatalities=0):
        self._incident_id = incident_id
        self._vehicle_id = vehicle_id
        self.injuries = injuries
        self.fatalities = fatalities

    @property
    def incident_id(self):
        return self._incident_id

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def injuries(self):
        return self._injuries

    @injuries.setter
    def injuries(self, value):
        if value < 0:
            raise ValueError("injuries must be >= 0")
        self._injuries = value

    @property
    def fatalities(self):
        return self._fatalities

    @fatalities.setter
    def fatalities(self, value):
        if value < 0:
            raise ValueError("fatalities must be >= 0")
        self._fatalities = value

class FuelRecord:
    def __init__(self, vehicle_id, litres, cost_ugx, odometer_km):
        self._vehicle_id = vehicle_id
        self.litres = litres
        self.cost_ugx = cost_ugx
        self.odometer_km = odometer_km

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def litres(self):
        return self._litres

    @litres.setter
    def litres(self, value):
        if value <= 0:
            raise ValueError("litres must be > 0")
        self._litres = value

    @property
    def cost_ugx(self):
        return self._cost_ugx

    @cost_ugx.setter
    def cost_ugx(self, value):
        if value < 0:
            raise ValueError("cost_ugx must be >= 0")
        self._cost_ugx = value

    @property
    def odometer_km(self):
        return self._odometer_km

    @odometer_km.setter
    def odometer_km(self, value):
        if value < 0:
            raise ValueError("odometer_km must be >= 0")
        self._odometer_km = value

class AuditEntry:
    def __init__(self, message):
        self._message = message

    @property
    def message(self):
        return self._message

def check():
    try:
        i = Incident("INC1", "V1", injuries=1, fatalities=0)
        assert i.injuries == 1 and i.fatalities == 0
        f = FuelRecord("V1", litres=40, cost_ugx=150000, odometer_km=10000)
        assert f.litres == 40 and f.cost_ugx == 150000 and f.odometer_km == 10000
        a = AuditEntry("created")
        assert a.message == "created"
        for bad in [lambda: Incident("X", "V1", injuries=-1),
                    lambda: Incident("X", "V1", fatalities=-1),
                    lambda: FuelRecord("V1", litres=0, cost_ugx=100, odometer_km=100),
                    lambda: FuelRecord("V1", litres=10, cost_ugx=-1, odometer_km=100),
                    lambda: FuelRecord("V1", litres=10, cost_ugx=100, odometer_km=-1)]:
            try:
                bad()
                return {"status": "FAIL", "message": "Invalid data was accepted"}
            except ValueError:
                pass
        return {"status": "PASS", "message": "M2 works: private fields + validation + audit getters only"}
    except Exception as e:
        return {"status": "FAIL", "message": str(e)}
