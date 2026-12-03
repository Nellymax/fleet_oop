# UML class diagrams

Each diagram below is a **starting point** written in Mermaid (it renders on GitHub
and in VS Code with a Mermaid extension; you can also paste the code into
https://mermaid.live to export a PNG/SVG for your slides).

Milestone 1 asks you to show inheritance, association/aggregation and
multiplicity, and to explain the relationship types. Edit your module's diagram as
your design changes, and write the explanation under the diagram.

Notation used:

- `<|--` inheritance (is-a)
- `o--` aggregation (has-a, parts can exist on their own)
- `--` association (uses / refers to)
- `"1"` and `"0..*"` multiplicity labels

## Module 1: Staff and Licences

```mermaid
classDiagram
    class Staff {
        <<abstract>>
        -int staff_id
        -str first_name
        -str last_name
        -str phone
        -str national_id
        -date hire_date
        +role_summary() str
        +can_be_assigned_vehicle() bool
    }
    class Driver { -str employment_status }
    class Mechanic { -str specialty }
    class SafetyOfficer { -str certification_no }
    class Dispatcher
    class Manager
    class DrivingLicence {
        -str licence_number
        -str licence_class
        -date issue_date
        -date expiry_date
        -str status
        +is_valid_on(date) bool
    }
    Staff <|-- Driver
    Staff <|-- Mechanic
    Staff <|-- SafetyOfficer
    Staff <|-- Dispatcher
    Staff <|-- Manager
    Driver "1" o-- "1..*" DrivingLicence : holds
```

**Relationship explanation:** Fleet uses aggregation because its vehicles belong to the registry while remaining independent domain objects. Vehicle uses inheritance for fuel-type specialisation and association for assignments. Make and model remain data to avoid class explosion.

## Module 2: Vehicles and Assignments

```mermaid
classDiagram
    class Vehicle {
        <<abstract>>
        -int vehicle_id
        -str plate_number
        -str make
        -str model
        -int manufacture_year
        -int seat_capacity
        -str status
        +fuel_cost_estimate(km) float
        +change_status(new_status)
    }
    class DieselVehicle
    class PetrolVehicle
    class VehicleAssignment {
        -int driver_id
        -date start_date
        -date end_date
        +close(end_date)
    }
    class Fleet {
        +add_vehicle(v)
        +assign(vehicle_id, driver_id, start)
    }
    Vehicle <|-- DieselVehicle
    Vehicle <|-- PetrolVehicle
    Fleet "1" o-- "0..*" Vehicle
    Vehicle "1" -- "0..*" VehicleAssignment : is assigned
```

**Relationship explanation:** Fleet uses aggregation because its vehicles belong to the registry while remaining independent domain objects. Vehicle uses inheritance for fuel-type specialisation and association for assignments. Make and model remain data to avoid class explosion.

## Module 3: Trips and Routes

```mermaid
classDiagram
    class Route {
        <<abstract>>
        -int route_id
        -str route_name
        -str origin
        -str destination
        -float distance_km
        +estimated_duration() float
        +fare_estimate() float
    }
    class ShortRoute
    class LongRoute
    class Trip {
        -int assignment_id
        -datetime scheduled_start
        -datetime actual_start
        -datetime actual_end
        -int passenger_count
        -str status
        +start()
        +complete()
        +cancel()
    }
    Route <|-- ShortRoute
    Route <|-- LongRoute
    Route "1" -- "0..*" Trip : used by
```

**Relationship explanation:** TODO

## Module 4: Maintenance and Inspections

```mermaid
classDiagram
    class MaintenanceJob {
        <<abstract>>
        -int vehicle_id
        -int mechanic_id
        -date start_date
        -date end_date
        -float cost
        -date next_service_date
        +priority() int
        +estimated_cost() float
        +close(end_date)
    }
    class RoutineService
    class Repair
    class EmergencyRepair
    class Inspection {
        -int vehicle_id
        -int inspector_id
        -date inspection_date
        -str result
        -str remarks
        +grounds_vehicle() bool
    }
    MaintenanceJob <|-- RoutineService
    MaintenanceJob <|-- Repair
    MaintenanceJob <|-- EmergencyRepair
```

**Relationship explanation:** TODO

## Module 5: Incidents, Fuel and Audit

```mermaid
classDiagram
    class Incident {
        <<abstract>>
        -int trip_id
        -datetime incident_date
        -str location
        -int injuries
        -int fatalities
        -str cause
        -str description
        +report_line() str
        +requires_vehicle_grounding() bool
    }
    class MinorIncident
    class ModerateIncident
    class SevereIncident
    class FatalIncident
    class FuelRecord {
        -int vehicle_id
        -date fuel_date
        -float litres
        -float cost_ugx
        -int odometer_km
    }
    class AuditEntry {
        -str table_name
        -int record_id
        -str action
        -str changed_by
        +describe() str
    }
    class AuditLog {
        +record(entry)
        +entries() list
    }
    Incident <|-- MinorIncident
    Incident <|-- ModerateIncident
    Incident <|-- SevereIncident
    Incident <|-- FatalIncident
    AuditLog "1" o-- "0..*" AuditEntry
```

**Relationship explanation:** TODO

## Cross-module note

Modules never import each other. Where one module needs to talk about another
(for example a Trip pointing at a driver's assignment) it stores a plain id. Those
references are shown in each module's hints, not as UML arrows.
