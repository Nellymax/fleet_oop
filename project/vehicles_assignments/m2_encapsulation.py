"""Encapsulation and Abstraction - Vehicles and Assignments."""
from datetime import date

TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "See the module docstring at the top of this file."


class Vehicle:
    VALID_STATUSES = ("Available", "On Trip", "Under Maintenance", "Retired")

    def __init__(self, vehicle_id, plate_number, make, model, manufacture_year, seat_capacity, status="Available"):
        if not isinstance(vehicle_id, int) or vehicle_id <= 0:
            raise ValueError("vehicle_id must be a positive integer")
        if not isinstance(plate_number, str) or not plate_number.strip():
            raise ValueError("plate_number cannot be empty")
        if not isinstance(make, str) or not make.strip():
            raise ValueError("make cannot be empty")
        if not isinstance(model, str) or not model.strip():
            raise ValueError("model cannot be empty")
        if not isinstance(manufacture_year, int) or manufacture_year < 1990:
            raise ValueError("manufacture_year must be at least 1990")
        if not isinstance(seat_capacity, int) or seat_capacity <= 0:
            raise ValueError("seat_capacity must be positive")
        if status not in self.VALID_STATUSES:
            raise ValueError("invalid vehicle status")

        self._vehicle_id = vehicle_id
        self._plate_number = plate_number.strip().upper()
        self._make = make.strip()
        self._model = model.strip()
        self._manufacture_year = manufacture_year
        self._seat_capacity = seat_capacity
        self._status = status

    @property
    def vehicle_id(self): return self._vehicle_id
    @property
    def plate_number(self): return self._plate_number
    @property
    def make(self): return self._make
    @property
    def model(self): return self._model
    @property
    def manufacture_year(self): return self._manufacture_year
    @property
    def year(self): return self._manufacture_year
    @property
    def seat_capacity(self): return self._seat_capacity
    @property
    def seats(self): return self._seat_capacity
    @property
    def status(self): return self._status

    def change_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("invalid vehicle status")
        if new_status == self._status:
            return
        if self._status == "Retired":
            raise ValueError("a retired vehicle cannot change status")
        legal_moves = {
            "Available": {"On Trip", "Under Maintenance", "Retired"},
            "On Trip": {"Available", "Under Maintenance", "Retired"},
            "Under Maintenance": {"Available", "Retired"},
        }
        if new_status not in legal_moves.get(self._status, set()):
            raise ValueError("illegal vehicle status change")
        self._status = new_status

    set_status = change_status

    def can_be_assigned(self):
        return self._status not in {"Under Maintenance", "Retired"}

    def fuel_cost_estimate(self, km):
        if not isinstance(km, (int, float)) or km < 0:
            raise ValueError("km cannot be negative")
        raise NotImplementedError("subclasses must implement fuel_cost_estimate")

    def describe(self):
        return f"{self.make} {self.model} ({self.plate_number})"


class VehicleAssignment:
    def __init__(self, vehicle_id, driver_id, start_date, end_date=None, assignment_id=None):
        if not isinstance(vehicle_id, int) or vehicle_id <= 0:
            raise ValueError("vehicle_id must be a positive integer")
        if not isinstance(driver_id, int) or driver_id <= 0:
            raise ValueError("driver_id must be a positive integer")
        if not isinstance(start_date, date):
            raise ValueError("start_date must be a datetime.date")
        if end_date is not None:
            if not isinstance(end_date, date):
                raise ValueError("end_date must be a datetime.date")
            if end_date < start_date:
                raise ValueError("end_date cannot be before start_date")
        if assignment_id is not None and (not isinstance(assignment_id, int) or assignment_id <= 0):
            raise ValueError("assignment_id must be a positive integer")
        self._assignment_id = assignment_id
        self._vehicle_id = vehicle_id
        self._driver_id = driver_id
        self._start_date = start_date
        self._end_date = end_date

    @property
    def assignment_id(self): return self._assignment_id
    @property
    def vehicle_id(self): return self._vehicle_id
    @property
    def driver_id(self): return self._driver_id
    @property
    def start_date(self): return self._start_date
    @property
    def end_date(self): return self._end_date
    @property
    def is_active(self): return self._end_date is None

    def close(self, end_date):
        if not isinstance(end_date, date):
            raise ValueError("end_date must be a datetime.date")
        if end_date < self._start_date:
            raise ValueError("end_date cannot be before start_date")
        self._end_date = end_date

    def overlaps(self, start_date, end_date=None):
        if not isinstance(start_date, date):
            raise ValueError("start_date must be a datetime.date")
        if end_date is not None and (not isinstance(end_date, date) or end_date < start_date):
            raise ValueError("invalid assignment date range")
        existing_end = self._end_date or date.max
        proposed_end = end_date or date.max
        return self._start_date <= proposed_end and start_date <= existing_end


class Fleet:
    def __init__(self):
        self._vehicles = {}
        self._assignments = []
        self._next_assignment_id = 1

    @property
    def vehicles(self): return list(self._vehicles.values())
    @property
    def assignments(self): return list(self._assignments)

    def add_vehicle(self, vehicle):
        if not isinstance(vehicle, Vehicle):
            raise ValueError("vehicle must be a Vehicle")
        if vehicle.vehicle_id in self._vehicles:
            raise ValueError("vehicle_id must be unique")
        for existing in self._vehicles.values():
            if existing.plate_number.upper() == vehicle.plate_number.upper():
                raise ValueError("plate_number must be unique")
        self._vehicles[vehicle.vehicle_id] = vehicle
        return vehicle

    def get_vehicle(self, vehicle_id):
        return self._vehicles.get(vehicle_id)

    def find_by_plate(self, plate_number):
        if not isinstance(plate_number, str):
            raise ValueError("plate_number must be a string")
        for vehicle in self._vehicles.values():
            if vehicle.plate_number.upper() == plate_number.strip().upper():
                return vehicle
        return None

    def assign(self, vehicle_id, driver_id, start_date, end_date=None, assignment_id=None):
        vehicle = self.get_vehicle(vehicle_id)
        if vehicle is None:
            raise ValueError("vehicle_id does not exist")
        if not vehicle.can_be_assigned():
            raise ValueError("a maintenance or retired vehicle cannot be assigned")
        for assignment in self._assignments:
            if assignment.vehicle_id == vehicle_id and assignment.overlaps(start_date, end_date):
                raise ValueError("assignment overlaps an existing assignment")
        if assignment_id is None:
            assignment_id = self._next_assignment_id
            self._next_assignment_id += 1
        assignment = VehicleAssignment(vehicle_id, driver_id, start_date, end_date, assignment_id)
        self._assignments.append(assignment)
        if end_date is None:
            vehicle.change_status("On Trip")
        return assignment

    def close_assignment(self, assignment_id, end_date):
        for assignment in self._assignments:
            if assignment.assignment_id == assignment_id:
                assignment.close(end_date)
                vehicle = self.get_vehicle(assignment.vehicle_id)
                if not any(a.vehicle_id == assignment.vehicle_id and a.is_active for a in self._assignments):
                    if vehicle.status != "Under Maintenance" and vehicle.status != "Retired":
                        vehicle.change_status("Available")
                return assignment
        raise ValueError("assignment_id does not exist")

    def total_fuel_cost_estimate(self, km):
        return sum(vehicle.fuel_cost_estimate(km) for vehicle in self._vehicles.values())


def check():
    try:
        vehicle = Vehicle(1, "UAA 001A", "Toyota", "Coaster", 2020, 30)
        VehicleAssignment(1, 10, date(2026, 1, 1), date(2026, 1, 2))
        try:
            VehicleAssignment(1, 10, date(2026, 1, 2), date(2026, 1, 1))
            return {"status": "FAIL", "message": "assignment accepted reversed dates"}
        except ValueError:
            pass
        return {"status": "PASS", "message": "Encapsulation and validation checks pass."}
    except (TypeError, ValueError) as exc:
        return {"status": "FAIL", "message": str(exc)}