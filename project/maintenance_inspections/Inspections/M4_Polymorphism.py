"""Maintenance and Inspections - MILESTONE 4: Polymorphism and Flexible Behavior

Demonstrates polymorphism via `priority()` and `estimated_cost()`.
Any new subclass (e.g., SecurityUpgrade) works automatically in MaintenanceQueue
without changing any queue logic.
"""
from abc import ABC, abstractmethod

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "Polymorphic priority sorting and cost calculation across fleet maintenance jobs."


class BaseMaintenanceJob(ABC):
    """Abstract interface defining polymorphic methods for all fleet maintenance job types."""

    def __init__(self, job_id: str, vehicle_id: str, base_cost: float):
        self.job_id = job_id
        self.vehicle_id = vehicle_id
        self.base_cost = float(base_cost)

    @abstractmethod
    def priority(self) -> int:
        """Return urgency rank (1 = highest priority)."""
        pass

    @abstractmethod
    def estimated_cost(self) -> float:
        """Return total estimated cost in UGX."""
        pass


class RoutineService(BaseMaintenanceJob):
    def priority(self) -> int:
        return 3

    def estimated_cost(self) -> float:
        # Base labor + 5% standard consumables allowance
        return self.base_cost * 1.05


class Repair(BaseMaintenanceJob):
    def __init__(self, job_id: str, vehicle_id: str, base_cost: float, parts_cost: float):
        super().__init__(job_id, vehicle_id, base_cost)
        self.parts_cost = float(parts_cost)

    def priority(self) -> int:
        return 2

    def estimated_cost(self) -> float:
        return self.base_cost + self.parts_cost


class EmergencyRepair(Repair):
    def __init__(self, job_id: str, vehicle_id: str, base_cost: float, parts_cost: float, callout_fee: float):
        super().__init__(job_id, vehicle_id, base_cost, parts_cost)
        self.callout_fee = float(callout_fee)

    def priority(self) -> int:
        return 1

    def estimated_cost(self) -> float:
        # 25% urgent SLA surcharge on labor + replacement parts + callout fee
        return (self.base_cost * 1.25) + self.parts_cost + self.callout_fee


class MaintenanceQueue:
    """Processes mixed fleet maintenance jobs uniformly through polymorphic methods."""

    def __init__(self):
        self._jobs: list[BaseMaintenanceJob] = []

    def add_job(self, job: BaseMaintenanceJob):
        self._jobs.append(job)

    def prioritized_jobs(self) -> list[BaseMaintenanceJob]:
        return sorted(self._jobs, key=lambda j: j.priority())

    def total_budget(self) -> float:
        return sum(j.estimated_cost() for j in self._jobs)


def demo():
    """Live presentation demo showing polymorphic dispatch on mixed fleet jobs."""
    queue = MaintenanceQueue()
    queue.add_job(RoutineService("SRV-01", "BUS-02", 100000))
    queue.add_job(EmergencyRepair("EMG-02", "TRUCK-01", 200000, 500000, 100000))
    queue.add_job(Repair("REP-03", "VAN-03", 150000, 250000))

    print("=== FLEET MAINTENANCE QUEUE ===")
    for job in queue.prioritized_jobs():
        print(f"Priority {job.priority()} | {job.__class__.__name__:<15} | "
              f"Vehicle: {job.vehicle_id:<12} | Est. Cost: UGX {job.estimated_cost():,.0f}")
    print(f"Total Estimated Budget: UGX {queue.total_budget():,.0f}")


def check():
    """Verify polymorphic sorting and cost calculations."""
    try:
        queue = MaintenanceQueue()
        j1 = RoutineService("J1", "BUS-01", 100)            # priority 3, cost 105
        j2 = EmergencyRepair("J2", "TRUCK-02", 100, 50, 25) # priority 1, cost 125 + 50 + 25 = 200
        j3 = Repair("J3", "VAN-03", 100, 40)                # priority 2, cost 140

        queue.add_job(j1)
        queue.add_job(j2)
        queue.add_job(j3)

        ordered = queue.prioritized_jobs()
        assert [j.job_id for j in ordered] == ["J2", "J3", "J1"]
        assert round(queue.total_budget(), 2) == 445.00

        return {"status": "PASS", "message": "Polymorphic priority() and estimated_cost() verified."}
    except Exception as exc:
        return {"status": "FAIL", "message": str(exc)}
