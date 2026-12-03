"""Maintenance and Inspections - MILESTONE 5: Testing, Data Integrity and Presentation

Enforces SACCO operational and data integrity rules:
1. Opening a job (no end_date) sets asset status to 'Under Maintenance'.
2. Closing a job returns the asset to 'Available' (unless suspended by a failed inspection).
3. A 'Fail' inspection sets asset status to 'Out of Service'.
4. Cost is never negative, and duplicate open jobs for the same asset are blocked.
5. Role verification: only 'technician' staff can execute jobs, and only 'safety_officer'
   staff can record inspections.
"""
from datetime import date

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "State-machine, role-verification, and data integrity assertions for SACCO assets."


class SaccoMaintenanceSystem:
    """Enforces state transitions, role permissions, and non-duplication rules."""

    ALLOWED_TECH_ROLES = {"technician", "mechanic"}
    ALLOWED_INSPECTOR_ROLES = {"safety_officer"}

    def __init__(self, staff_roles: dict[str, str]):
        # Example: {"STF-01": "technician", "STF-02": "safety_officer"}
        self._staff_roles = dict(staff_roles)
        self._asset_status: dict[str, str] = {}
        self._open_jobs: dict[str, dict] = {}
        self._inspections: list[dict] = []

    def get_asset_status(self, asset_id: str) -> str:
        return self._asset_status.get(asset_id, "Available")

    def open_job(self, job_id: str, asset_id: str, technician_id: str, start_date: date, cost: float):
        if self._staff_roles.get(technician_id) not in self.ALLOWED_TECH_ROLES:
            raise ValueError(f"Staff '{technician_id}' does not have technician permissions.")
        if cost < 0:
            raise ValueError("Maintenance cost cannot be negative.")
        if asset_id in self._open_jobs:
            raise ValueError(f"Asset '{asset_id}' already has an active open job.")

        self._open_jobs[asset_id] = {
            "job_id": job_id,
            "technician_id": technician_id,
            "start_date": start_date,
            "cost": float(cost),
        }
        self._asset_status[asset_id] = "Under Maintenance"

    def close_job(self, asset_id: str, end_date: date):
        if asset_id not in self._open_jobs:
            raise ValueError(f"No open job exists for asset '{asset_id}'.")
        job = self._open_jobs[asset_id]
        if end_date < job["start_date"]:
            raise ValueError("end_date cannot be before start_date.")

        del self._open_jobs[asset_id]
        if self._asset_status.get(asset_id) != "Out of Service":
            self._asset_status[asset_id] = "Available"

    def record_inspection(self, inspection_id: str, asset_id: str, inspector_id: str, result: str):
        if self._staff_roles.get(inspector_id) not in self.ALLOWED_INSPECTOR_ROLES:
            raise ValueError(f"Staff '{inspector_id}' does not have safety_officer permissions.")
        if result not in {"Pass", "Fail", "Conditional"}:
            raise ValueError("Inspection result must be Pass, Fail, or Conditional.")

        self._inspections.append({
            "inspection_id": inspection_id,
            "asset_id": asset_id,
            "inspector_id": inspector_id,
            "result": result,
        })

        if result == "Fail":
            self._asset_status[asset_id] = "Out of Service"
        elif result == "Pass" and asset_id not in self._open_jobs:
            self._asset_status[asset_id] = "Available"


def check():
    """Run all SACCO data integrity and role enforcement checks."""
    try:
        staff = {
            "STF-10": "technician",
            "STF-20": "safety_officer",
            "STF-30": "teller",
        }
        sys = SaccoMaintenanceSystem(staff)
        asset = "ATM-BRANCH-02"

        # 1. Reject unauthorized staff opening a job
        try:
            sys.open_job("J1", asset, "STF-30", date(2026, 10, 1), 100000)
            return {"status": "FAIL", "message": "Allowed teller to open maintenance job."}
        except ValueError:
            pass

        # 2. Reject negative cost
        try:
            sys.open_job("J1", asset, "STF-10", date(2026, 10, 1), -5000)
            return {"status": "FAIL", "message": "Allowed negative job cost."}
        except ValueError:
            pass

        # 3. Open job puts asset Under Maintenance
        sys.open_job("J1", asset, "STF-10", date(2026, 10, 1), 100000)
        assert sys.get_asset_status(asset) == "Under Maintenance"

        # 4. Reject duplicate open job on same asset
        try:
            sys.open_job("J2", asset, "STF-10", date(2026, 10, 2), 50000)
            return {"status": "FAIL", "message": "Allowed duplicate open job on same asset."}
        except ValueError:
            pass

        # 5. Closing job makes asset Available again
        sys.close_job(asset, date(2026, 10, 2))
        assert sys.get_asset_status(asset) == "Available"

        # 6. Reject technician conducting safety inspection
        try:
            sys.record_inspection("I1", asset, "STF-10", "Pass")
            return {"status": "FAIL", "message": "Allowed technician to perform inspection."}
        except ValueError:
            pass

        # 7. Failed inspection puts asset Out of Service
        sys.record_inspection("I1", asset, "STF-20", "Fail")
        assert sys.get_asset_status(asset) == "Out of Service"

        return {"status": "PASS", "message": "All SACCO integrity, role, and state transition checks passed."}
    except Exception as exc:
        return {"status": "FAIL", "message": str(exc)}
