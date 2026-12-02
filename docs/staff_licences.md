# Module 1: Staff and Licences

- **Owner:** TODO: put your name here
- **Package:** `project/staff_licences/`
- **Main classes (suggested):** Staff, Driver, Mechanic, SafetyOfficer, Dispatcher, Manager, DrivingLicence
- **Test file:** `tests/test_staff_licences.py`
- **UML:** see the `staff_licences` diagram in [uml.md](uml.md)
- **Assumptions:** see [assumptions.md](assumptions.md) (add module-specific ones under your heading)

This module is independent: it must not import any other module in `project/`.
It covers all five milestones by itself, so the table below is your map.

| # | Milestone | Marks | File |
|---|-----------|-------|------|
| 1 | Object-Oriented Design & UML Modelling | 20 | `project/staff_licences/m1_design.py` |
| 2 | Encapsulation and Abstraction | 20 | `project/staff_licences/m2_encapsulation.py` |
| 3 | Inheritance and Code Reusability | 20 | `project/staff_licences/m3_inheritance.py` |
| 4 | Polymorphism and Flexible Behavior | 20 | `project/staff_licences/m4_polymorphism.py` |
| 5 | Testing, Data Integrity and Presentation | 20 | `project/staff_licences/m5_integrity.py` |

Quick commands:

```bash
python main.py --module staff_licences
pytest tests/test_staff_licences.py
```

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/staff_licences/m1_design.py`
- **Where tested:** `tests/test_staff_licences.py`
- **Status:** TODO

**Hint for this module:** Candidate classes: Staff (base), Driver, Mechanic, SafetyOfficer, Dispatcher, Manager, DrivingLicence. Relationships: Staff <|-- each role (inheritance); Driver 1 o-- 1..* DrivingLicence (aggregation).

**To do**
- [ ] Identify the main classes, their attributes, methods and relationships for THIS module.
- [ ] Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
- [ ] Explain, in docs/staff_licences.md, why you chose each relationship type.
- [ ] Record your class list in the DESIGN dictionary below so main.py can see it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/staff_licences/m2_encapsulation.py`
- **Where tested:** `tests/test_staff_licences.py`
- **Status:** TODO

**Hint for this module:** Private: _phone, _national_id, _hire_date, _employment_status. Validate: names not empty, phone and national_id not empty, licence expiry_date later than issue_date, licence_class not empty.

**To do**
- [ ] Implement the core classes of this module in Python 3.x.
- [ ] Make attributes private/protected (_name or __name) and expose them through properties or methods.
- [ ] Hide internal details behind a small, clean public interface.
- [ ] Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/staff_licences/m3_inheritance.py`
- **Where tested:** `tests/test_staff_licences.py`
- **Status:** TODO

**Hint for this module:** Base Staff holds the shared attributes. Driver adds employment_status (Active/Suspended/Retired) and licences; Mechanic adds specialty; SafetyOfficer adds certification_no. Risk to discuss: fragile base class / deep hierarchies. Keep it one level deep and use composition for DrivingLicence.

**To do**
- [ ] Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
- [ ] Put shared attributes and behaviour in the base class; put only what differs in subclasses.
- [ ] Show the reuse (for example call super().__init__ and reuse base methods).
- [ ] In docs/staff_licences.md, discuss ONE design risk of inheritance and how you avoided it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/staff_licences/m4_polymorphism.py`
- **Where tested:** `tests/test_staff_licences.py`
- **Status:** TODO

**Hint for this module:** A role_summary() (or introduce()) method on Staff, overridden per role, called over a mixed list of staff. A can_be_assigned_vehicle() method that is True only for a Driver with a valid, unexpired licence.

**To do**
- [ ] Give the base class (or an abstract interface) one method that every subclass overrides differently.
- [ ] Write a short demo that loops over a mixed list of subclass objects and calls that one method.
- [ ] Show how a NEW subclass could be added without changing the calling code.
- [ ] Put the demo in the demo() function below so it can be run during the presentation.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/staff_licences/m5_integrity.py`
- **Where tested:** `tests/test_staff_licences.py`
- **Status:** TODO

**Hint for this module:** Rules: phone and national_id unique; a Suspended/Retired driver, or one without a valid unexpired licence, cannot be assigned a vehicle; licence dates consistent; illegal status changes rejected (e.g. Retired -> Active).

**To do**
- [ ] Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
- [ ] Write tests in tests/test_staff_licences.py (pytest) that try to break each rule and confirm it is rejected.
- [ ] Replace the TODO in check() with real assertions that return PASS or FAIL.
- [ ] Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)
