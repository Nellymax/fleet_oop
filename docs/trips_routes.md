# Module 3: Trips and Routes

- **Owner:** TODO: put your name here
- **Package:** `project/trips_routes/`
- **Main classes (suggested):** Route, ShortRoute, LongRoute, Trip
- **Test file:** `tests/test_trips_routes.py`
- **UML:** see the `trips_routes` diagram in [uml.md](uml.md)
- **Assumptions:** see [assumptions.md](assumptions.md) (add module-specific ones under your heading)

This module is independent: it must not import any other module in `project/`.
It covers all five milestones by itself, so the table below is your map.

| # | Milestone | Marks | File |
|---|-----------|-------|------|
| 1 | Object-Oriented Design & UML Modelling | 20 | `project/trips_routes/m1_design.py` |
| 2 | Encapsulation and Abstraction | 20 | `project/trips_routes/m2_encapsulation.py` |
| 3 | Inheritance and Code Reusability | 20 | `project/trips_routes/m3_inheritance.py` |
| 4 | Polymorphism and Flexible Behavior | 20 | `project/trips_routes/m4_polymorphism.py` |
| 5 | Testing, Data Integrity and Presentation | 20 | `project/trips_routes/m5_integrity.py` |

Quick commands:

```bash
python main.py --module trips_routes
pytest tests/test_trips_routes.py
```

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/trips_routes/m1_design.py`
- **Where tested:** `tests/test_trips_routes.py`
- **Status:** TODO

**Hint for this module:** Candidate classes: Route (base), ShortRoute, LongRoute, Trip. Relationships: Route 1 -- 0..* Trip (association). A Trip refers to its vehicle assignment by assignment_id only (no import from another module).

**To do**
- [ ] Identify the main classes, their attributes, methods and relationships for THIS module.
- [ ] Draw a UML class diagram (docs/uml.md holds the starter) showing inheritance, association/aggregation and multiplicity.
- [ ] Explain, in docs/trips_routes.md, why you chose each relationship type.
- [ ] Record your class list in the DESIGN dictionary below so main.py can see it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/trips_routes/m2_encapsulation.py`
- **Where tested:** `tests/test_trips_routes.py`
- **Status:** TODO

**Hint for this module:** Private: _distance_km, _passenger_count, _status, _actual_start, _actual_end. Validate: distance > 0, passenger_count >= 0, actual_end not before actual_start, origin/destination not empty.

**To do**
- [ ] Implement the core classes of this module in Python 3.x.
- [ ] Make attributes private/protected (_name or __name) and expose them through properties or methods.
- [ ] Hide internal details behind a small, clean public interface.
- [ ] Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/trips_routes/m3_inheritance.py`
- **Where tested:** `tests/test_trips_routes.py`
- **Status:** TODO

**Hint for this module:** Route holds name, origin, destination, distance; ShortRoute and LongRoute specialise timing and fare rules (pick your own distance threshold and state it in docs/assumptions.md). Risk to discuss: subclasses that override too much; keep shared rules in the base.

**To do**
- [ ] Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
- [ ] Put shared attributes and behaviour in the base class; put only what differs in subclasses.
- [ ] Show the reuse (for example call super().__init__ and reuse base methods).
- [ ] In docs/trips_routes.md, discuss ONE design risk of inheritance and how you avoided it.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/trips_routes/m4_polymorphism.py`
- **Where tested:** `tests/test_trips_routes.py`
- **Status:** TODO

**Hint for this module:** estimated_duration() and fare_estimate() overridden by ShortRoute/LongRoute; a planner loops over a mixed list of routes and prints the estimates.

**To do**
- [ ] Give the base class (or an abstract interface) one method that every subclass overrides differently.
- [ ] Write a short demo that loops over a mixed list of subclass objects and calls that one method.
- [ ] Show how a NEW subclass could be added without changing the calling code.
- [ ] Put the demo in the demo() function below so it can be run during the presentation.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/trips_routes/m5_integrity.py`
- **Where tested:** `tests/test_trips_routes.py`
- **Status:** TODO

**Hint for this module:** Rules: legal trip transitions only (Scheduled -> In Progress -> Completed, Scheduled -> Cancelled); a cancelled trip cannot start; passenger_count cannot exceed seat capacity (pass capacity in as a number); completed trips cannot be edited.

**To do**
- [ ] Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
- [ ] Write tests in tests/test_trips_routes.py (pytest) that try to break each rule and confirm it is rejected.
- [ ] Replace the TODO in check() with real assertions that return PASS or FAIL.
- [ ] Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

**Evidence to show on presentation day:** TODO (screenshot, diagram or demo output)
