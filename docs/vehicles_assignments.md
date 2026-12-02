# Module 2: Vehicles and Assignments

- **Owner:** Member 2
- **Package:** `project/vehicles_assignments/`
- **Main classes (suggested):** Vehicle, DieselVehicle, PetrolVehicle, VehicleAssignment, Fleet
- **Test file:** `tests/test_vehicles_assignments.py`
- **UML:** see the `vehicles_assignments` diagram in [uml.md](uml.md)
- **Assumptions:** see [assumptions.md](assumptions.md) (add module-specific ones under your heading)

This module is independent: it must not import any other module in `project/`.
It covers all five milestones by itself, so the table below is your map.

| # | Milestone | Marks | File |
|---|-----------|-------|------|
| 1 | Object-Oriented Design & UML Modelling | 20 | `project/vehicles_assignments/m1_design.py` |
| 2 | Encapsulation and Abstraction | 20 | `project/vehicles_assignments/m2_encapsulation.py` |
| 3 | Inheritance and Code Reusability | 20 | `project/vehicles_assignments/m3_inheritance.py` |
| 4 | Polymorphism and Flexible Behavior | 20 | `project/vehicles_assignments/m4_polymorphism.py` |
| 5 | Testing, Data Integrity and Presentation | 20 | `project/vehicles_assignments/m5_integrity.py` |

Quick commands:

```bash
python main.py --module vehicles_assignments
pytest tests/test_vehicles_assignments.py
```

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/vehicles_assignments/m1_design.py`
- **Where tested:** `tests/test_vehicles_assignments.py`
- **Status:** PASS

**Hint for this module:** Candidate classes: Vehicle (base), DieselVehicle, PetrolVehicle, VehicleAssignment, Fleet (registry). Relationships: Fleet 1 o-- 0..* Vehicle (aggregation); Vehicle 1 -- 0..* VehicleAssignment (association). Refer to drivers by driver_id only.

**To do**
- [x] Identify the main classes, their attributes, methods and relationships for THIS module.
- [x] Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
- [x] Explain, in docs/vehicles_assignments.md, why you chose each relationship type.
- [x] Record your class list in the DESIGN dictionary below so main.py can see it.

**Evidence to show on presentation day:** Run `python main.py --module vehicles_assignments -v` and the Milestone 4 demo.

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/vehicles_assignments/m2_encapsulation.py`
- **Where tested:** `tests/test_vehicles_assignments.py`
- **Status:** PASS

**Hint for this module:** Private: _plate_number, _seat_capacity, _manufacture_year, _status. Validate: plate not empty, seat_capacity > 0, manufacture_year >= 1990, assignment end_date not before start_date. Status changes only through methods.

**To do**
- [x] Implement the core classes of this module in Python 3.x.
- [x] Make attributes private/protected (_name or __name) and expose them through properties or methods.
- [x] Hide internal details behind a small, clean public interface.
- [x] Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

**Evidence to show on presentation day:** Run `python main.py --module vehicles_assignments -v` and the Milestone 4 demo.

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/vehicles_assignments/m3_inheritance.py`
- **Where tested:** `tests/test_vehicles_assignments.py`
- **Status:** PASS

**Hint for this module:** Vehicle holds plate, make, model, year, seats, status. DieselVehicle and PetrolVehicle specialise fuel type and cost per km. Risk to discuss: a subclass for every make/model (class explosion). Keep make/model as data, not classes.

**To do**
- [x] Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
- [x] Put shared attributes and behaviour in the base class; put only what differs in subclasses.
- [x] Show the reuse (for example call super().__init__ and reuse base methods).
- [x] In docs/vehicles_assignments.md, discuss ONE design risk of inheritance and how you avoided it.

**Evidence to show on presentation day:** Run `python main.py --module vehicles_assignments -v` and the Milestone 4 demo.

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/vehicles_assignments/m4_polymorphism.py`
- **Where tested:** `tests/test_vehicles_assignments.py`
- **Status:** PASS

**Hint for this module:** A fuel_cost_estimate(km) method (or describe()) overridden per fuel type; the Fleet loops over a mixed list of vehicles and totals the estimate.

**To do**
- [x] Give the base class (or an abstract interface) one method that every subclass overrides differently.
- [x] Write a short demo that loops over a mixed list of subclass objects and calls that one method.
- [x] Show how a NEW subclass could be added without changing the calling code.
- [x] Put the demo in the demo() function below so it can be run during the presentation.

**Evidence to show on presentation day:** Run `python main.py --module vehicles_assignments -v` and the Milestone 4 demo.

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/vehicles_assignments/m5_integrity.py`
- **Where tested:** `tests/test_vehicles_assignments.py`
- **Status:** PASS

**Hint for this module:** Rules: legal status moves (Available <-> On Trip, any -> Under Maintenance, Retired is final); a vehicle that is Under Maintenance or Retired cannot be assigned; no overlapping assignment for the same vehicle; plate numbers unique.

**To do**
- [x] Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
- [x] Write tests in tests/test_vehicles_assignments.py (pytest) that try to break each rule and confirm it is rejected.
- [x] Replace the TODO in check() with real assertions that return PASS or FAIL.
- [x] Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

**Evidence to show on presentation day:** Run `python main.py --module vehicles_assignments -v` and the Milestone 4 demo.
`n`n## Implementation Notes`n`n- Fleet uses aggregation for vehicles because vehicles can exist independently of one fleet registry.`n- VehicleAssignment is associated with Vehicle and stores only `driver_id`, avoiding cross-module imports.`n- Diesel and petrol subclasses keep make/model as Vehicle data, avoiding a class for every make or model.`n- Retired vehicles are final; maintenance and retired vehicles cannot be assigned; overlapping assignments are rejected.`n