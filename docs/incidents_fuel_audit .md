# Incidents, Fuel and Audit - UML Diagram
By Kasana Brenda - Module: Incidents, Fuel and Audit

## UML Class Diagram

```mermaid
classDiagram
    class Incident {
        - incident_id: str
        - description: str
        - severity: str
        - injuries: int
        - fatalities: int
        + report_line(): str
        + describe(): str
    }
    class Minor {
        + report_line(): str
    }
    class Severe {
        + report_line(): str
    }
    class Fatal {
        + report_line(): str
    }
    class Vehicle {
        - plate: str
        - _odometer: int
        - _fuel_litres: float
        + get_odometer(): int
        + set_odometer(v): bool
        + add_fuel(litres)
    }
    class AuditLog {
        - _entries: list
        + add(entry)
        + get_entries(): list
    }

    Incident <|-- Minor
    Incident <|-- Severe
    Incident <|-- Fatal
    Vehicle "1" --> "*" Incident : has
    AuditLog --> Incident : records describe()
