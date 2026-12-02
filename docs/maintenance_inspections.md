# Module 4: Maintenance and Inspections

- **Owner:** TODO: put your name here
- **Package:** `project/maintenance_inspections/`
- **Main classes (suggested):** MaintenanceJob, RoutineService, Repair, EmergencyRepair, Inspection
- **Test file:** `tests/test_maintenance_inspections.py`
- **UML:** see the `maintenance_inspections` diagram in [uml.md](uml.md)
- **Assumptions:** see [assumptions.md](assumptions.md) (add module-specific ones under your heading)

This module is independent: it must not import any other module in `project/`.
It covers all five milestones by itself, so the table below is your map.

| # | Milestone | Marks | File |
|---|-----------|-------|------|
| 1 | Object-Oriented Design & UML Modelling | 20 | `project/maintenance_inspections/m1_design.py` |
| 2 | Encapsulation and Abstraction | 20 | `project/maintenance_inspections/m2_encapsulation.py` |
| 3 | Inheritance and Code Reusability | 20 | `project/maintenance_inspections/m3_inheritance.py` |
| 4 | Polymorphism and Flexible Behavior | 20 | `project/maintenance_inspections/m4_polymorphism.py` |
| 5 | Testing, Data Integrity and Presentation | 20 | `project/maintenance_inspections/m5_integrity.py` |

Quick commands:

```bash
python main.py --module maintenance_inspections
pytest tests/test_maintenance_inspections.py
```

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/maintenance_inspections/m1_design.py`
- **Where tested:** `tests/test_maintenance_inspections.py`
- **Status:** TODO

**Hint for this module:** Candidate classes: MaintenanceJob (base), RoutineService, Repair, EmergencyRepair, Inspection. Relationships: MaintenanceJob and Inspection each point to a vehicle_id (association); mechanic_id / inspector_id are plain ids.

**To do**
- [ ] Identify the main classes, their attributes, methods and relationships for THIS module.
- [ ] Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
- [ ] Explain, in docs/maintenance_inspections.md, why you chose each relationship type.
- [ ] Record your class list in the DESIGN dictionary below so main.py can see it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/maintenance_inspections/m2_encapsulation.py`
- **Where tested:** `tests/test_maintenance_inspections.py`
- **Status:** TODO

**Hint for this module:** Private: _cost, _start_date, _end_date, _next_service_date, _result. Validate: cost >= 0, end_date not before start_date, result one of Pass/Fail/Conditional, remarks length limit.

**To do**
- [ ] Implement the core classes of this module in Python 3.x.
- [ ] Make attributes private/protected (_name or __name) and expose them through properties or methods.
- [ ] Hide internal details behind a small, clean public interface.
- [ ] Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/maintenance_inspections/m3_inheritance.py`
- **Where tested:** `tests/test_maintenance_inspections.py`
- **Status:** TODO

**Hint for this module:** MaintenanceJob holds vehicle, mechanic, dates, cost; RoutineService/Repair/EmergencyRepair specialise priority and cost rules. Risk to discuss: base class that knows too much about subclasses. Keep the base generic.

**To do**
- [ ] Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
- [ ] Put shared attributes and behaviour in the base class; put only what differs in subclasses.
- [ ] Show the reuse (for example call super().__init__ and reuse base methods).
- [ ] In docs/maintenance_inspections.md, discuss ONE design risk of inheritance and how you avoided it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/maintenance_inspections/m4_polymorphism.py`
- **Where tested:** `tests/test_maintenance_inspections.py`
- **Status:** TODO

**Hint for this module:** priority() and estimated_cost() overridden per job type; a workshop queue sorts and processes a mixed list of jobs through the same calls.

**To do**
- [ ] Give the base class (or an abstract interface) one method that every subclass overrides differently.
- [ ] Write a short demo that loops over a mixed list of subclass objects and calls that one method.
- [ ] Show how a NEW subclass could be added without changing the calling code.
- [ ] Put the demo in the demo() function below so it can be run during the presentation.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/maintenance_inspections/m5_integrity.py`
- **Where tested:** `tests/test_maintenance_inspections.py`
- **Status:** TODO

**Hint for this module:** Rules: an open job (no end_date) puts the vehicle Under Maintenance; closing it makes the vehicle Available again; a Fail inspection grounds the vehicle; cost never negative; only a mechanic id may be a job's mechanic and only a safety-officer id may inspect (check roles passed in as data).

**To do**
- [ ] Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
- [ ] Write tests in tests/test_maintenance_inspections.py (pytest) that try to break each rule and confirm it is rejected.
- [ ] Replace the TODO in check() with real assertions that return PASS or FAIL.
- [ ] Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)
