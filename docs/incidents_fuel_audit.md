# Module 5: Incidents, Fuel and Audit

- **Owner:** TODO: put your name here
- **Package:** `project/incidents_fuel_audit/`
- **Main classes (suggested):** Incident, MinorIncident, ModerateIncident, SevereIncident, FatalIncident, FuelRecord, AuditEntry, AuditLog
- **Test file:** `tests/test_incidents_fuel_audit.py`
- **UML:** see the `incidents_fuel_audit` diagram in [uml.md](uml.md)
- **Assumptions:** see [assumptions.md](assumptions.md) (add module-specific ones under your heading)

This module is independent: it must not import any other module in `project/`.
It covers all five milestones by itself, so the table below is your map.

| # | Milestone | Marks | File |
|---|-----------|-------|------|
| 1 | Object-Oriented Design & UML Modelling | 20 | `project/incidents_fuel_audit/m1_design.py` |
| 2 | Encapsulation and Abstraction | 20 | `project/incidents_fuel_audit/m2_encapsulation.py` |
| 3 | Inheritance and Code Reusability | 20 | `project/incidents_fuel_audit/m3_inheritance.py` |
| 4 | Polymorphism and Flexible Behavior | 20 | `project/incidents_fuel_audit/m4_polymorphism.py` |
| 5 | Testing, Data Integrity and Presentation | 20 | `project/incidents_fuel_audit/m5_integrity.py` |

Quick commands:

```bash
python main.py --module incidents_fuel_audit
pytest tests/test_incidents_fuel_audit.py
```

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/incidents_fuel_audit/m1_design.py`
- **Where tested:** `tests/test_incidents_fuel_audit.py`
- **Status:** TODO

**Hint for this module:** Candidate classes: Incident (base) with severity subclasses, FuelRecord, AuditEntry, AuditLog. Relationships: AuditLog 1 o-- 0..* AuditEntry (aggregation); Incident and FuelRecord refer to trip_id / vehicle_id only.

**To do**
- [ ] Identify the main classes, their attributes, methods and relationships for THIS module.
- [ ] Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
- [ ] Explain, in docs/incidents_fuel_audit.md, why you chose each relationship type.
- [ ] Record your class list in the DESIGN dictionary below so main.py can see it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/incidents_fuel_audit/m2_encapsulation.py`
- **Where tested:** `tests/test_incidents_fuel_audit.py`
- **Status:** TODO

**Hint for this module:** Private: _injuries, _fatalities, _litres, _cost_ugx, _odometer_km, audit entry fields. Validate: injuries and fatalities >= 0, litres > 0, cost >= 0, odometer >= 0. Audit entries have getters only (no setters).

**To do**
- [ ] Implement the core classes of this module in Python 3.x.
- [ ] Make attributes private/protected (_name or __name) and expose them through properties or methods.
- [ ] Hide internal details behind a small, clean public interface.
- [ ] Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/incidents_fuel_audit/m3_inheritance.py`
- **Where tested:** `tests/test_incidents_fuel_audit.py`
- **Status:** TODO

**Hint for this module:** Incident holds trip, date, location, injuries, fatalities, cause; MinorIncident ... FatalIncident specialise reporting rules. Risk to discuss: severity as a class vs an attribute when severity can change; state your choice and why.

**To do**
- [ ] Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
- [ ] Put shared attributes and behaviour in the base class; put only what differs in subclasses.
- [ ] Show the reuse (for example call super().__init__ and reuse base methods).
- [ ] In docs/incidents_fuel_audit.md, discuss ONE design risk of inheritance and how you avoided it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/incidents_fuel_audit/m4_polymorphism.py`
- **Where tested:** `tests/test_incidents_fuel_audit.py`
- **Status:** TODO

**Hint for this module:** report_line() and requires_vehicle_grounding() overridden per severity; AuditLog.record() accepts any object with a describe() method (duck typing / common interface).

**To do**
- [ ] Give the base class (or an abstract interface) one method that every subclass overrides differently.
- [ ] Write a short demo that loops over a mixed list of subclass objects and calls that one method.
- [ ] Show how a NEW subclass could be added without changing the calling code.
- [ ] Put the demo in the demo() function below so it can be run during the presentation.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/incidents_fuel_audit/m5_integrity.py`
- **Where tested:** `tests/test_incidents_fuel_audit.py`
- **Status:** TODO

**Hint for this module:** Rules: Severe/Fatal incidents need a description; fatalities > 0 means the incident must be Fatal; odometer readings for a vehicle never go down; the audit log is append-only (no edit, no delete).

**To do**
- [ ] Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
- [ ] Write tests in tests/test_incidents_fuel_audit.py (pytest) that try to break each rule and confirm it is rejected.
- [ ] Replace the TODO in check() with real assertions that return PASS or FAIL.
- [ ] Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)
