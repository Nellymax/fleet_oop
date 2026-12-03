"""Maintenance and Inspections - MILESTONE 2: Encapsulation and Abstraction

Encapsulates fleet vehicle maintenance and compliance inspection records with
private/protected attributes and strict validation.
"""
from datetime import date

TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "Encapsulated MaintenanceJob and Inspection classes with property validation."


class MaintenanceJob:
    """Encapsulates a maintenance record for a fleet vehicle."""

    def __init__(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, cost: float = 0.0):
        if not job_id or not job_id.strip():
            raise ValueError("job_id cannot be empty.")
        if not vehicle_id or not vehicle_id.strip():
            raise ValueError("vehicle_id cannot be empty.")
        if not technician_id or not technician_id.strip():
            raise ValueError("technician_id cannot be empty.")

        self._job_id = job_id.strip()
        self._vehicle_id = vehicle_id.strip()
        self._technician_id = technician_id.strip()
        self._start_date = start_date
        self._end_date = None
        self._next_service_date = None
        self.cost = cost  # Validates via setter

    @property
    def job_id(self) -> str:
        return self._job_id

    @property
    def vehicle_id(self) -> str:
        return self._vehicle_id

    @property
    def technician_id(self) -> str:
        return self._technician_id

    @property
    def cost(self) -> float:
        return self._cost

    @cost.setter
    def cost(self, value: float):
        if value < 0:
            raise ValueError("Maintenance cost cannot be negative.")
        self._cost = float(value)

    @property
    def start_date(self) -> date:
        return self._start_date

    @property
    def end_date(self) -> date | None:
        return self._end_date

    @property
    def next_service_date(self) -> date | None:
        return self._next_service_date

    def complete_job(self, end_date: date, next_service_date: date | None = None):
        """Close the maintenance job and enforce chronological date rules."""
        if end_date < self._start_date:
            raise ValueError("end_date cannot be before start_date.")
        if next_service_date is not None and next_service_date <= end_date:
            raise ValueError("next_service_date must be after end_date.")
        self._end_date = end_date
        self._next_service_date = next_service_date


class Inspection:
    """Encapsulates a fleet vehicle safety, roadworthiness, or compliance inspection."""

    VALID_RESULTS = {"Pass", "Fail", "Conditional"}
    MAX_REMARKS_LENGTH = 200

    def __init__(self, inspection_id: str, vehicle_id: str, inspector_id: str, result: str, remarks: str = ""):
        if not inspection_id or not vehicle_id or not inspector_id:
            raise ValueError("inspection_id, vehicle_id, and inspector_id are required.")
        self._inspection_id = inspection_id
        self._vehicle_id = vehicle_id
        self._inspector_id = inspector_id
        self.result = result
        self.remarks = remarks

    @property
    def result(self) -> str:
        return self._result

    @result.setter
    def result(self, value: str):
        if value not in self.VALID_RESULTS:
            raise ValueError(f"Invalid result '{value}'. Must be one of {self.VALID_RESULTS}.")
        self._result = value

    @property
    def remarks(self) -> str:
        return self._remarks

    @remarks.setter
    def remarks(self, value: str):
        if len(value) > self.MAX_REMARKS_LENGTH:
            raise ValueError(f"Remarks exceed maximum length of {self.MAX_REMARKS_LENGTH} characters.")
        self._remarks = value


def check():
    """Verify encapsulation and input validation rules."""
    try:
        job = MaintenanceJob("JOB-001", "TRUCK-04", "TECH-04", date(2026, 8, 10), 250000)
        assert job.cost == 250000.0
        assert job.end_date is None

        # Reject negative cost
        try:
            job.cost = -100
            return {"status": "FAIL", "message": "Allowed negative maintenance cost."}
        except ValueError:
            pass

        # Reject end_date before start_date
        try:
            job.complete_job(date(2026, 8, 9))
            return {"status": "FAIL", "message": "Allowed end_date before start_date."}
        except ValueError:
            pass

        # Reject invalid inspection result
        try:
            Inspection("INSP-01", "BUS-01", "INSPECTOR-01", "Pending")
            return {"status": "FAIL", "message": "Allowed invalid inspection result."}
        except ValueError:
            pass

        # Reject oversized remarks
        try:
            Inspection("INSP-02", "BUS-01", "INSPECTOR-01", "Pass", "x" * 201)
            return {"status": "FAIL", "message": "Allowed remarks over 200 characters."}
        except ValueError:
            pass

        return {"status": "PASS", "message": "Encapsulation and validation checks passed."}
    except Exception as exc:
        return {"status": "FAIL", "message": str(exc)}
