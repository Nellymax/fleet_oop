# Fleet Management System - CSC2105 Object Oriented Programming Project

A team project (5 members) for the CSC2105 Advent 2026 project-based exam. The
system models a passenger-bus fleet: staff and licences, vehicles and assignments,
trips and routes, maintenance and inspections, and incidents, fuel and audit.

It is pure Python OOP - **no database connection**.

## The idea

Each member owns **one module**, and each module covers **all five milestones**
by itself:

| # | Milestone | Marks |
|---|-----------|-------|
| 1 | Object-Oriented Design & UML Modelling | 20 |
| 2 | Encapsulation and Abstraction | 20 |
| 3 | Inheritance and Code Reusability | 20 |
| 4 | Polymorphism and Flexible Behavior | 20 |
| 5 | Testing, Data Integrity and Presentation | 20 |

Modules are **independent**: one module failing must never break another.
`main.py` imports them all and runs every milestone check, reporting a broken
module instead of crashing.

## Modules and owners

| # | Module | Package | Owner |
|---|--------|---------|-------|
| Namatovu Maxensia | Staff and Licences | `project/staff_licences/` | TODO |
| Engwau Fidel | Vehicles and Assignments | `project/vehicles_assignments/` | TODO |
| Emuron Joy | Trips and Routes | `project/trips_routes/` | TODO |
| Okware Gerald | Maintenance and Inspections | `project/maintenance_inspections/` | TODO |
| Kasana Brenda | Incidents, Fuel and Audit | `project/incidents_fuel_audit/` | TODO |

## Folder layout

```
README.md            this file
requirements.txt     pytest
pytest.ini           tells pytest where the code is
main.py              runs all modules together
project/
  <module>/          one folder per module
    __init__.py      module registry: points to all 5 milestones, run_all()
    m1_design.py             Milestone 1 - design and UML
    m2_encapsulation.py      Milestone 2 - encapsulation and abstraction
    m3_inheritance.py        Milestone 3 - inheritance and reuse
    m4_polymorphism.py       Milestone 4 - polymorphism (+ demo())
    m5_integrity.py          Milestone 5 - integrity and testing
docs/
  <module>.md        one doc per module, maps the 5 milestones
  assumptions.md     team and per-module assumptions
  uml.md             starter UML class diagrams (Mermaid)
tests/
  test_<module>.py   pytest file for each module
  test_main.py       checks that the modules work together
```

## Setup and run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python main.py                   # all modules
python main.py --module trips_routes -v
pytest                           # all tests
pytest tests/test_trips_routes.py
```

## How each member works

1. Open `docs/<your module>.md` and fill in your name.
2. Work through `m1` to `m5` in your module folder. Each file starts with
   plain instructions and hints. Replace them with your own work.
3. In every file, `check()` returns `TODO` until you finish, then `PASS`
   (or `FAIL` with a message).
4. Add pytest tests in `tests/test_<your module>.py` that try to break your rules.
5. Update your UML in `docs/uml.md` and write your assumptions in `docs/assumptions.md`.
6. Never import another module. Use plain ids if you need to refer to another module's data.

## Status colours in main.py

- `PASS` the milestone is done and its check holds
- `TODO` not finished yet (allowed, exit code stays 0)
- `FAIL` / `ERROR` / `IMPORT-ERROR` something is broken (exit code 1)

## Presentation and submission

Present physically, then upload the slides and documentation to UCU Moodle.
Suggested use of this repo: the UML from `docs/uml.md`, one live `demo()` per
module (Milestone 4), and a `python main.py` + `pytest` run for Milestone 5.
