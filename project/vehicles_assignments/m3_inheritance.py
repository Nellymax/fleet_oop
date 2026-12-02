"""Inheritance and Code Reusability - Vehicles and Assignments."""
from .m2_encapsulation import Vehicle

TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "See the module docstring at the top of this file."


class DieselVehicle(Vehicle):
    def __init__(self, vehicle_id, plate_number, make, model, manufacture_year, seat_capacity,
                 status="Available", cost_per_km=1800.0):
        super().__init__(vehicle_id, plate_number, make, model, manufacture_year, seat_capacity, status)
        if not isinstance(cost_per_km, (int, float)) or cost_per_km < 0:
            raise ValueError("cost_per_km cannot be negative")
        self._cost_per_km = float(cost_per_km)

    @property
    def cost_per_km(self): return self._cost_per_km

    def fuel_cost_estimate(self, km):
        if not isinstance(km, (int, float)) or km < 0:
            raise ValueError("km cannot be negative")
        return float(km) * self._cost_per_km


class PetrolVehicle(Vehicle):
    def __init__(self, vehicle_id, plate_number, make, model, manufacture_year, seat_capacity,
                 status="Available", cost_per_km=2400.0):
        super().__init__(vehicle_id, plate_number, make, model, manufacture_year, seat_capacity, status)
        if not isinstance(cost_per_km, (int, float)) or cost_per_km < 0:
            raise ValueError("cost_per_km cannot be negative")
        self._cost_per_km = float(cost_per_km)

    @property
    def cost_per_km(self): return self._cost_per_km

    def fuel_cost_estimate(self, km):
        if not isinstance(km, (int, float)) or km < 0:
            raise ValueError("km cannot be negative")
        return float(km) * self._cost_per_km


def check():
    diesel = DieselVehicle(1, "UAA 001A", "Isuzu", "Coach", 2020, 45)
    petrol = PetrolVehicle(2, "UAA 002A", "Toyota", "Hiace", 2021, 14)
    if not isinstance(diesel, Vehicle) or not isinstance(petrol, Vehicle):
        return {"status": "FAIL", "message": "fuel vehicles do not inherit Vehicle"}
    if diesel.fuel_cost_estimate(10) == petrol.fuel_cost_estimate(10):
        return {"status": "FAIL", "message": "subclass estimates are identical"}
    return {"status": "PASS", "message": "Vehicle inheritance hierarchy works."}