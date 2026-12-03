"""Maintenance and Inspections - MILESTONE 3: Inheritance and Code Reusability

DESIGN RISK & MITIGATION:
- Risk: Tight coupling / Fragile Base Class where MaintenanceJob knows too much
  about subclass types (e.g., checking `isinstance` inside the parent class).
- Mitigation: Keep MaintenanceJob completely generic—holding only shared fields
  (vehicle_id, technician_id, dates, base_cost) and common lifecycle methods, while
  subclasses define specialized attributes and cost/priority rules.
"""
from datetime import date

TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "Base MaintenanceJob extended by RoutineService, Repair, and EmergencyRepair."


class MaintenanceJob:
    """Generic base class for all fleet vehicle maintenance tasks."""

    def __init__(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, base_cost: float):
        if base_cost < 0:
            raise ValueError("base_cost cannot be negative.")
        self.job_id = job_id
        self.vehicle_id = vehicle_id
        self.technician_id = technician_id
        self.start_date = start_date
        self.end_date = None
        self.base_cost = float(base_cost)

    def close_job(self, end_date: date):
        if end_date < self.start_date:
            raise ValueError("end_date cannot be earlier than start_date.")
        self.end_date = end_date

    def format_ticket(self) -> str:
        state = "Closed" if self.end_date else "Open"
        return f"[{self.job_id}] Vehicle: {self.vehicle_id} | Status: {state}"


class RoutineService(MaintenanceJob):
    """Scheduled preventative maintenance (e.g., backup generator servicing, UPS battery test)."""

    def __init__(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, base_cost: float, interval_days: int):
        super().__init__(job_id, vehicle_id, technician_id, start_date, base_cost)
        if interval_days <= 0:
            raise ValueError("interval_days must be positive.")
        self.interval_days = interval_days
        self.priority_rank = 3


class Repair(MaintenanceJob):
    """Standard corrective vehicle repair (e.g., engine, tire, or electrical work)."""

    def __init__(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, base_cost: float, parts_cost: float):
        super().__init__(job_id, vehicle_id, technician_id, start_date, base_cost)
        if parts_cost < 0:
            raise ValueError("parts_cost cannot be negative.")
        self.parts_cost = float(parts_cost)
        self.priority_rank = 2


class EmergencyRepair(Repair):
    """Urgent fleet repair (e.g., a roadside breakdown or brake-system failure)."""

    def __init__(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, base_cost: float, parts_cost: float, emergency_fee: float):
        super().__init__(job_id, vehicle_id, technician_id, start_date, base_cost, parts_cost)
        if emergency_fee < 0:
            raise ValueError("emergency_fee cannot be negative.")
        self.emergency_fee = float(emergency_fee)
        self.priority_rank = 1


def check():
    """Verify inheritance hierarchy and super() attribute/method reuse."""
    try:
        dt = date(2026, 9, 1)
        routine = RoutineService("J-10", "BUS-10", "TECH-01", dt, 120000, 90)
        emergency = EmergencyRepair("J-11", "TRUCK-11", "TECH-02", dt, 200000, 450000, 100000)

        assert isinstance(routine, MaintenanceJob)
        assert isinstance(emergency, Repair) and isinstance(emergency, MaintenanceJob)
        assert routine.format_ticket() == "[J-10] Vehicle: BUS-10 | Status: Open"
        assert emergency.priority_rank < routine.priority_rank

        return {"status": "PASS", "message": "Inheritance hierarchy and super() reuse verified."}
    except Exception as exc:
        return {"status": "FAIL", "message": str(exc)}
