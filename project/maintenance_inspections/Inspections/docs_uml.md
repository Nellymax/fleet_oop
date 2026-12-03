classDiagram
    direction TB

    class BaseMaintenanceJob {
        <<abstract>>
        #_job_id: str
        #_asset_id: str
        #_technician_id: str
        #_start_date: date
        #_end_date: date | None
        #_base_cost: float
        +job_id: str
        +asset_id: str
        +cost: float
        +close_job(end_date: date) void
        +priority()* int
        +estimated_cost()* float
    }

    class RoutineService {
        +interval_days: int
        +priority() int
        +estimated_cost() float
    }

    class Repair {
        +parts_cost: float
        +priority() int
        +estimated_cost() float
    }

    class EmergencyRepair {
        +callout_fee: float
        +priority() int
        +estimated_cost() float
    }

    class Inspection {
        -_inspection_id: str
        -_asset_id: str
        -_inspector_id: str
        -_result: str
        -_remarks: str
        +result: str
        +remarks: str
    }

    class MaintenanceQueue {
        -_jobs: list~BaseMaintenanceJob~
        +add_job(job: BaseMaintenanceJob) void
        +prioritized_jobs() list~BaseMaintenanceJob~
        +total_budget() float
    }

    class SaccoMaintenanceSystem {
        -_staff_roles: dict~str, str~
        -_asset_status: dict~str, str~
        -_open_jobs: dict~str, dict~
        -_inspections: list~dict~
        +get_asset_status(asset_id: str) str
        +open_job(job_id, asset_id, technician_id, start_date, cost) void
        +close_job(asset_id, end_date) void
        +record_inspection(inspection_id, asset_id, inspector_id, result) void
    }

    %% Inheritance Relationships
    BaseMaintenanceJob <|-- RoutineService : extends
    BaseMaintenanceJob <|-- Repair : extends
    Repair <|-- EmergencyRepair : extends

    %% Aggregation & Composition Relationships
    MaintenanceQueue o-- "0..*" BaseMaintenanceJob : schedules & budgets
    SaccoMaintenanceSystem *-- "0..*" BaseMaintenanceJob : manages active jobs
    SaccoMaintenanceSystem *-- "0..*" Inspection : records audits
