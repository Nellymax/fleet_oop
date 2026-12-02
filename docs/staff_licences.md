# Module 1: Staff and Licences

- **Owner:** TODO: put your name here
- **Package:** `project/staff_licences/`
- **Main classes:** Staff (abstract), Driver, Mechanic, SafetyOfficer, Dispatcher, Manager, DrivingLicence, StaffRegistry
- **Test file:** `tests/test_staff_licences.py`
- **UML:** the diagram under Milestone 1 below (the starter in [uml.md](uml.md) can be replaced with it)
- **Assumptions:** listed at the end of this file, ready to copy under "1. Staff and Licences" in [assumptions.md](assumptions.md)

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
python main.py --module staff_licences -v
pytest tests/test_staff_licences.py
python -c "from project.staff_licences.m4_polymorphism import demo; demo()"
```

**How the files fit together.** The milestone files build on each other inside this
module only: `m2` (core classes) -> `m3` (roles) -> `m4` (polymorphism) and `m5`
(registry). `m1` checks its plan against all of them. Nothing imports another module of
`project/`.

## Milestone 1: Object-Oriented Design & UML Modelling

- **Where in code:** `project/staff_licences/m1_design.py`
- **Where tested:** `tests/test_staff_licences.py` (`test_design_dictionary_matches_the_code`)
- **Status:** DONE

The `DESIGN` and `RELATIONSHIPS` tables in `m1_design.py` are the class plan. Its
`check()` loads every planned class from the real code and confirms each inheritance
link and that `Staff` is abstract, so the plan cannot drift away from what was built.

| Class | Represents | Key attributes | Key methods |
|-------|------------|----------------|-------------|
| `Staff` (abstract) | any employee | staff_id, first_name, last_name, phone, national_id, hire_date | `role_summary()`, `assignment_blockers()`, `can_be_assigned_vehicle()`, `rename()` |
| `Driver` | a bus driver | employment_status, licences | `suspend()`, `reinstate()`, `retire()`, `add_licence()`, `valid_licences()` |
| `Mechanic` | services vehicles | specialty | `role_summary()` |
| `SafetyOfficer` | certifies safety | certification_no | `role_summary()` |
| `Dispatcher` | schedules trips and drivers | (none extra) | `role_summary()` |
| `Manager` | oversees operations | (none extra) | `role_summary()` |
| `DrivingLicence` | one licence | licence_number, licence_class, issue_date, expiry_date | `is_valid_on()`, `renew()` |
| `StaffRegistry` | all staff, with the cross-person rules | (private indexes) | `add()`, `update_phone()`, `require_assignable()` |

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
        +assignment_blockers(on) list
        +can_be_assigned_vehicle(on) bool
        +rename(first, last)
    }
    class Driver {
        -str employment_status
        -list licences
        +suspend()
        +reinstate()
        +retire()
        +add_licence(licence)
        +valid_licences(on) tuple
    }
    class Mechanic { -str specialty }
    class SafetyOfficer { -str certification_no }
    class Dispatcher
    class Manager
    class DrivingLicence {
        -str licence_number
        -str licence_class
        -date issue_date
        -date expiry_date
        +is_valid_on(on) bool
        +renew(new_expiry)
    }
    class StaffRegistry {
        +add(staff)
        +update_phone(staff_id, phone)
        +require_assignable(staff_id, on) Staff
    }
    Staff <|-- Driver
    Staff <|-- Mechanic
    Staff <|-- SafetyOfficer
    Staff <|-- Dispatcher
    Staff <|-- Manager
    Driver "1" o-- "1..*" DrivingLicence : holds
    StaffRegistry "1" o-- "0..*" Staff : holds
```

**Why each relationship type**

- **Inheritance (`Staff <|-- each role`)** because each role *is a* member of staff and
  shares everything in `Staff`; only the extra data and the way each role describes
  itself differ. The test is "can I say 'a Driver is a Staff'?" - yes.
- **Aggregation, `Driver 1 o-- 1..* DrivingLicence`** because a driver *has* licences, which
  is not the same as *being* one. A licence has its own number, class and dates, and its
  own life (it is renewed, it expires). `1..*` because a driver needs at least one licence
  to be useful; the code allows a driver with none (a new hire whose licence is still being
  captured), and such a driver is simply blocked from vehicle assignment until one is added.
  I chose aggregation rather than composition because a licence is a record that can
  outlive a posting, not a private part that dies with the driver object.
- **Aggregation, `StaffRegistry 1 o-- 0..* Staff`** because the registry collects staff
  to enforce rules that no single person object can see (a duplicate phone belongs to
  *two* people). The staff exist without the registry, so it is aggregation.
- **No inheritance for `DrivingLicence`** (it does not extend `Staff` or anything else):
  nothing about a licence is shared with a person.

**Evidence to show on presentation day:** the diagram above (render at
https://mermaid.live for the slide) and the output of `python main.py --module staff_licences -v`
showing M1 `PASS` (8 classes and 7 relationships match the code).

## Milestone 2: Encapsulation and Abstraction

- **Where in code:** `project/staff_licences/m2_encapsulation.py`
- **Where tested:** `tests/test_staff_licences.py` (`TestLicenceValidation`, `TestStaffValidation`, `TestEncapsulation`, `TestAbstraction`)
- **Status:** DONE

**Encapsulation**

- Every attribute is private (`_phone`, `_national_id`, `_hire_date`, ...). Outside code
  reads them through read-only properties, so `staff.phone = "x"` raises `AttributeError`.
- State changes only through methods that validate first: `DrivingLicence.renew()`,
  `Staff.rename()` (both names are checked before either is stored), `Driver.suspend()`
  and friends, and `StaffRegistry.update_phone()`.
- Bad data raises `ValueError`; nothing is silently corrected.

| Field | Rule |
|-------|------|
| first_name, last_name | not empty |
| phone | not empty; 7 to 15 digits with an optional leading `+` (spaces and dashes allowed) |
| national_id | not empty; letters and digits only |
| hire_date | a real date, not in the future |
| staff_id | a positive whole number |
| licence_number, licence_class | not empty |
| issue_date, expiry_date | real dates; `expiry_date` strictly later than `issue_date` |
| renewal | the new expiry must be later than the current one |

**Abstraction**

- `Staff` is an abstract class (`abc.ABC`): it cannot be created, and a role that does not
  write its own `role_summary()` cannot be created either. That is the contract every role
  has to meet.
- Callers see a small interface: `role`, `full_name`, `role_summary()`,
  `can_be_assigned_vehicle()`. *How* a role decides whether it can take a vehicle is
  hidden behind that one call.

**Evidence to show on presentation day:** in a Python shell, show `Staff(...)` raising
`TypeError`, `staff.phone = "x"` raising `AttributeError`, and a licence with an expiry
before its issue date raising `ValueError`. `python main.py --module staff_licences -v`
shows M2 `PASS`.

## Milestone 3: Inheritance and Code Reusability

- **Where in code:** `project/staff_licences/m3_inheritance.py`
- **Where tested:** `tests/test_staff_licences.py` (`TestInheritance`)
- **Status:** DONE

```
Staff (abstract)
 |-- Driver          + employment_status, licences
 |-- Mechanic        + specialty
 |-- SafetyOfficer   + certification_no
 |-- Dispatcher      (nothing extra)
 `-- Manager         (nothing extra)
```

- **Shared in the base class:** ids, names, phone, national id, hire date, all their
  validation, `rename()`, `full_name`, and the rule `can_be_assigned_vehicle()`.
  No subclass repeats any of it (the milestone check confirms none of these names is
  redefined in a subclass).
- **Reuse:** every subclass calls `super().__init__()` and then adds only what is new.
  New fields reuse the `require_text()` helper from `m2`. `Driver` overrides one small hook
  (`assignment_blockers`) and inherits `can_be_assigned_vehicle()` unchanged.

**One design risk of inheritance, and how it was avoided: the fragile base class.**
When many classes sit on top of one base class (or sit in a deep chain), a change to the
base can quietly break subclasses that depended on its internals, and a deep hierarchy is
hard to reason about. Three choices keep that risk small here:

1. The hierarchy is **one level deep**: every role extends `Staff` directly, nothing
   extends a role.
2. `Staff` keeps its data **private**, so subclasses use its public interface instead of
   reaching into its fields. Changing how `Staff` stores a name cannot break a subclass.
3. The licences are **held by a `Driver`** (composition/aggregation), not inherited. There
   is no `LicensedStaff` layer in the middle, and the licence rules live in `DrivingLicence`
   where they can change without touching the staff classes.

**Evidence to show on presentation day:** `Driver.__mro__` printed in a shell (Driver, Staff,
ABC, object), and `python main.py --module staff_licences -v` showing M3 `PASS`.

## Milestone 4: Polymorphism and Flexible Behavior

- **Where in code:** `project/staff_licences/m4_polymorphism.py`
- **Where tested:** `tests/test_staff_licences.py` (`TestPolymorphism`)
- **Status:** DONE

**The polymorphic calls** (declared on `Staff`, overridden by the roles):

- `role_summary()` - every role describes itself differently.
- `assignment_blockers(on)` / `can_be_assigned_vehicle(on)` - `Staff` answers "no"; `Driver`
  overrides the blockers with the real rules (status must be Active and at least one licence
  must be valid on the date). So the answer is True only for a fit driver.

**The calling code** is two short functions, `role_summaries()` and `assignable_staff()`.
They loop over any mixed list of `Staff` and call the methods. They contain no `isinstance`
and no `if role == ...`.

**A new subclass without changing the calling code:** `TrainingInstructor` (a demo-only
extra role in `m4`) extends `Staff` and writes `role_summary()`. That is all; the same two
functions handle it. This is the open/closed idea: open to new roles, closed to changes in
the code that uses them.

**Run the live demo:** `python -c "from project.staff_licences.m4_polymorphism import demo; demo()"`

```
=== 1. role_summary(): same call, a different answer per class ===
   Driver Amina Nakato (#1): Active, 1 valid licence(s) of 1
   Driver Brian Okello (#2): Suspended, 1 valid licence(s) of 1
   Driver Cissy Namatovu (#3): Active, 0 valid licence(s) of 1
   Mechanic David Mugisha (#4): specialises in Brake systems
   Safety Officer Esther Auma (#5): certified, no. SO-2041
   Dispatcher Fred Kato (#6): schedules trips and drivers
   Manager Grace Nabirye (#7): oversees fleet operations

=== 2. can_be_assigned_vehicle(): True only for a fit driver ===
   Driver          Amina Nakato     YES
   Driver          Brian Okello     no  (driver is Suspended)
   Driver          Cissy Namatovu   no  (driver has no valid, unexpired licence)
   Mechanic        David Mugisha    no  (a Mechanic cannot be assigned a vehicle)
   Safety Officer  Esther Auma      no  (a Safety Officer cannot be assigned a vehicle)
   Dispatcher      Fred Kato        no  (a Dispatcher cannot be assigned a vehicle)
   Manager         Grace Nabirye    no  (a Manager cannot be assigned a vehicle)

=== 3. A new subclass, with the calling code unchanged ===
   Training Instructor Hellen Achieng (#8): teaches defensive driving
   assignable now: ['Amina Nakato']
```

**Evidence to show on presentation day:** the demo output above, run live.

## Milestone 5: Testing, Data Integrity and Presentation

- **Where in code:** `project/staff_licences/m5_integrity.py`
- **Where tested:** `tests/test_staff_licences.py` (`TestEmploymentStatus`, `TestVehicleAssignmentRule`, `TestStaffRegistry`)
- **Status:** DONE

Integrity rules are split by who can see the problem:

| Rule | Enforced in | Rejected with |
|------|-------------|---------------|
| no empty names / phone / national_id / licence fields; no future hire date; positive id | `Staff`, `DrivingLicence` (m2) | `ValueError` |
| licence expiry later than issue; a renewal only moves expiry later | `DrivingLicence` (m2) | `ValueError` |
| same licence number twice on one driver (any letter case) | `Driver.add_licence` (m3) | `ValueError` |
| status changes: Active <-> Suspended, either -> Retired; **Retired is final** (Retired -> Active rejected); repeating the same status rejected | `Driver` (m3) | `ValueError` |
| staff_id, phone and national_id unique (phone ignoring spaces/dashes, national id ignoring case) | `StaffRegistry.add` (m5) | `DuplicateStaffError` |
| phone change cannot steal another person's number | `StaffRegistry.update_phone` (m5) | `DuplicateStaffError` |
| a failed `add` / `update_phone` changes nothing | `StaffRegistry` (m5) | - |
| a Suspended or Retired driver, one with no valid unexpired licence, or any non-driver cannot be assigned a vehicle | `StaffRegistry.require_assignable` (m5) | `AssignmentNotAllowed` |

`require_assignable(staff_id, on)` is the hook the rest of the system uses: the vehicle
module never imports this one, it passes a plain `staff_id` and gets back a yes or an
`AssignmentNotAllowed` that says why.

**Testing.** `tests/test_staff_licences.py` has the original structure tests plus tests
that try to break every rule: each bad value, each illegal status move, each duplicate, the
boundary days of a licence (issue day and expiry day are both valid, the day before and
after are not), and a rejected add that must leave the registry untouched. All dates are
fixed or passed in with `on=`, so the tests give the same result on any day. A deliberate
check: when a rule was temporarily broken in the code (expiry equal to issue allowed,
Retired -> Active allowed, duplicate phones allowed, suspended driver assignable,
expiry day excluded), the tests failed each time.

**Presentation notes (2-3 minutes)**

1. *Design (20 s).* "Staff and Licences models who works for the bus company and whether
   a driver is allowed on the road. One abstract class `Staff`, five roles under it, a
   `DrivingLicence` that a driver holds, and a `StaffRegistry` that enforces the rules
   that need to compare people." Show the diagram.
2. *Encapsulation and abstraction (30 s).* "Everything is private and read-only; the only
   way to change state is a method that validates. `Staff` is abstract: you cannot create
   one, and a role must say how it describes itself." Live: try `staff.phone = "x"`.
3. *Inheritance (30 s).* "One level deep, shared code once in `Staff`. The risk of
   inheritance is a fragile base class, so I kept it shallow, kept data private, and used
   a has-a relationship for licences instead of inheriting."
4. *Polymorphism (45 s).* Run `demo()`. "Same call, different answer per class. Then I add a
   new role, `TrainingInstructor`, and the calling code does not change."
5. *Integrity and testing (30 s).* "Duplicates, Retired-is-final, and the assignment rule
   are all enforced and each one has a test that tries to break it." Run
   `python main.py --module staff_licences -v` (five `PASS`) and `pytest tests/test_staff_licences.py`.
6. *Close (10 s).* "The vehicle module only needs a staff id and `require_assignable` -
   modules stay independent."

**Evidence to show on presentation day:** `python main.py --module staff_licences -v`
(all five `PASS`) and `pytest tests/test_staff_licences.py` (all green), then the demo.

## Assumptions for this module

Copy these under "1. Staff and Licences" in [assumptions.md](assumptions.md).

- Phone numbers are 7 to 15 digits with an optional leading `+`; spaces and dashes are
  allowed when typing but ignored when checking for duplicates. No country is enforced.
- A national id is letters and digits only, with no fixed length. Duplicates ignore case.
- `staff_id` is a positive whole number supplied by the caller, not generated here.
- `hire_date` cannot be in the future.
- A licence is valid from its issue date through its expiry date, both days included.
- A licence number is unique within one driver (ignoring case), not across the company.
- `employment_status` (Active / Suspended / Retired) belongs to `Driver` only, as in the
  starter UML. Other roles have no status in this module.
- Retired is final. Repeating the current status (Suspended -> Suspended) is also rejected.
- Only a `Driver` can be assigned a vehicle. A driver with no licence at all is allowed to
  exist but is blocked from assignment.
- Phone uniqueness across the company holds as long as phone changes go through
  `StaffRegistry.update_phone()`; `Staff._change_phone()` is protected for that reason.
- Questions that depend on today's date accept an `on=` date, which defaults to today.
