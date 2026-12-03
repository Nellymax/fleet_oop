"""Maintenance and Inspections - MILESTONE 5: Testing, Data Integrity and Presentation

Enforces fleet operational and data integrity rules:
1. Opening a job (no end_date) sets vehicle status to 'Under Maintenance'.
2. Closing a job returns the vehicle to 'Available' (unless suspended by a failed inspection).
3. A 'Fail' inspection sets vehicle status to 'Out of Service'.
4. Cost is never negative, and duplicate open jobs for the same vehicle are blocked.
5. Role verification: only 'technician' staff can execute jobs, and only 'vehicle_inspector'
   staff can record inspections.
"""
from datetime import date

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "State-machine, role-verification, and data integrity assertions for fleet vehicles."


class FleetMaintenanceSystem:
    """Enforces state transitions, role permissions, and non-duplication rules."""

    ALLOWED_TECH_ROLES = {"technician", "mechanic"}
    ALLOWED_INSPECTOR_ROLES = {"vehicle_inspector"}

    def __init__(self, staff_roles: dict[str, str]):
        # Example: {"STF-01": "technician", "STF-02": "vehicle_inspector"}
        self._staff_roles = dict(staff_roles)
        self._vehicle_status: dict[str, str] = {}
        self._open_jobs: dict[str, dict] = {}
        self._inspections: list[dict] = []

    def get_vehicle_status(self, vehicle_id: str) -> str:
        return self._vehicle_status.get(vehicle_id, "Available")

    def open_job(self, job_id: str, vehicle_id: str, technician_id: str, start_date: date, cost: float):
        if self._staff_roles.get(technician_id) not in self.ALLOWED_TECH_ROLES:
            raise ValueError(f"Staff '{technician_id}' does not have technician permissions.")
        if cost < 0:
            raise ValueError("Maintenance cost cannot be negative.")
        if vehicle_id in self._open_jobs:
            raise ValueError(f"Vehicle '{vehicle_id}' already has an active open job.")

        self._open_jobs[vehicle_id] = {
            "job_id": job_id,
            "technician_id": technician_id,
            "start_date": start_date,
            "cost": float(cost),
        }
        self._vehicle_status[vehicle_id] = "Under Maintenance"

    def close_job(self, vehicle_id: str, end_date: date):
        if vehicle_id not in self._open_jobs:
            raise ValueError(f"No open job exists for vehicle '{vehicle_id}'.")
        job = self._open_jobs[vehicle_id]
        if end_date < job["start_date"]:
            raise ValueError("end_date cannot be before start_date.")

        del self._open_jobs[vehicle_id]
        if self._vehicle_status.get(vehicle_id) != "Out of Service":
            self._vehicle_status[vehicle_id] = "Available"

    def record_inspection(self, inspection_id: str, vehicle_id: str, inspector_id: str, result: str):
        if self._staff_roles.get(inspector_id) not in self.ALLOWED_INSPECTOR_ROLES:
            raise ValueError(f"Staff '{inspector_id}' does not have vehicle_inspector permissions.")
        if result not in {"Pass", "Fail", "Conditional"}:
            raise ValueError("Inspection result must be Pass, Fail, or Conditional.")

        self._inspections.append({
            "inspection_id": inspection_id,
            "vehicle_id": vehicle_id,
            "inspector_id": inspector_id,
            "result": result,
        })

        if result == "Fail":
            self._vehicle_status[vehicle_id] = "Out of Service"
        elif result == "Pass" and vehicle_id not in self._open_jobs:
            self._vehicle_status[vehicle_id] = "Available"


def check():
    """Run all fleet data integrity and role enforcement checks."""
    try:
        staff = {
            "STF-10": "technician",
            "STF-20": "vehicle_inspector",
            "STF-30": "dispatcher",
        }
        fleet = FleetMaintenanceSystem(staff)
        vehicle = "BUS-02"

        # 1. Reject unauthorized staff opening a job
        try:
            fleet.open_job("J1", vehicle, "STF-30", date(2026, 10, 1), 100000)
            return {"status": "FAIL", "message": "Allowed dispatcher to open maintenance job."}
        except ValueError:
            pass

        # 2. Reject negative cost
        try:
            fleet.open_job("J1", vehicle, "STF-10", date(2026, 10, 1), -5000)
            return {"status": "FAIL", "message": "Allowed negative job cost."}
        except ValueError:
            pass

        # 3. Open job puts asset Under Maintenance
        fleet.open_job("J1", vehicle, "STF-10", date(2026, 10, 1), 100000)
        assert fleet.get_vehicle_status(vehicle) == "Under Maintenance"

        # 4. Reject duplicate open job on same asset
        try:
            fleet.open_job("J2", vehicle, "STF-10", date(2026, 10, 2), 50000)
            return {"status": "FAIL", "message": "Allowed duplicate open job on same vehicle."}
        except ValueError:
            pass

        # 5. Closing job makes asset Available again
        fleet.close_job(vehicle, date(2026, 10, 2))
        assert fleet.get_vehicle_status(vehicle) == "Available"

        # 6. Reject technician conducting safety inspection
        try:
            fleet.record_inspection("I1", vehicle, "STF-10", "Pass")
            return {"status": "FAIL", "message": "Allowed technician to perform inspection."}
        except ValueError:
            pass

        # 7. Failed inspection puts asset Out of Service
        fleet.record_inspection("I1", vehicle, "STF-20", "Fail")
        assert fleet.get_vehicle_status(vehicle) == "Out of Service"

        return {"status": "PASS", "message": "All fleet integrity, role, and state transition checks passed."}
    except Exception as exc:
        return {"status": "FAIL", "message": str(exc)}
