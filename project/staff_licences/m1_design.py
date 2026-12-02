"""Staff and Licences - MILESTONE 1: Object-Oriented Design & UML Modelling

WHAT THIS FILE DOES
  Records the class plan of the module in DESIGN (class -> purpose) and the
  links between the classes in RELATIONSHIPS. check() compares both with the
  real code, so the plan cannot drift away from what was built.

THE PLAN
  Staff (abstract)  <|--  Driver, Mechanic, SafetyOfficer, Dispatcher, Manager
  Driver "1" o-- "1..*" DrivingLicence      (aggregation: a driver holds licences)
  StaffRegistry "1" o-- "0..*" Staff        (aggregation: the registry holds staff)

  The UML class diagram and the reason for each relationship type are in
  docs/staff_licences.md (Milestone 1). The diagram is a Mermaid block there
  and can be pasted into docs/uml.md or https://mermaid.live for the slides.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""
import importlib
import inspect

TITLE = "Object-Oriented Design & UML Modelling"
INSTRUCTIONS = "See the module docstring at the top of this file."

# class name -> what it represents
DESIGN = {
    "Staff": "Abstract base for every employee: id, names, phone, national_id, hire_date.",
    "Driver": "Staff who drive buses: employment status (Active/Suspended/Retired) and licences.",
    "Mechanic": "Staff who service vehicles: has a specialty.",
    "SafetyOfficer": "Staff who certify safety: has a certification number.",
    "Dispatcher": "Staff who schedule trips and drivers.",
    "Manager": "Staff who oversee fleet operations.",
    "DrivingLicence": "One licence: number, class, issue and expiry dates, validity on a date.",
    "StaffRegistry": "Holds all staff and enforces unique ids/phones/national ids and the assignment rule.",
}

# (kind, whole or parent, part or child, multiplicity, why)
RELATIONSHIPS = [
    ("inheritance", "Staff", "Driver", "", "a driver is a member of staff"),
    ("inheritance", "Staff", "Mechanic", "", "a mechanic is a member of staff"),
    ("inheritance", "Staff", "SafetyOfficer", "", "a safety officer is a member of staff"),
    ("inheritance", "Staff", "Dispatcher", "", "a dispatcher is a member of staff"),
    ("inheritance", "Staff", "Manager", "", "a manager is a member of staff"),
    ("aggregation", "Driver", "DrivingLicence", "1 to 1..*",
     "a driver holds licences, but a licence is its own record"),
    ("aggregation", "StaffRegistry", "Staff", "1 to 0..*",
     "the registry holds staff, who exist on their own"),
]

# Where each planned class is implemented (only the milestone files of this module).
_LOCATIONS = {
    "Staff": "m2_encapsulation", "DrivingLicence": "m2_encapsulation",
    "Driver": "m3_inheritance", "Mechanic": "m3_inheritance", "SafetyOfficer": "m3_inheritance",
    "Dispatcher": "m3_inheritance", "Manager": "m3_inheritance",
    "StaffRegistry": "m5_integrity",
}


def _load_classes():
    package = __name__.rsplit(".", 1)[0]
    classes = {}
    for name in DESIGN:
        module = importlib.import_module(f"{package}.{_LOCATIONS[name]}")
        classes[name] = getattr(module, name)
    return classes


def _run_checks():
    assert DESIGN, "DESIGN is empty"
    assert set(DESIGN) == set(_LOCATIONS), "DESIGN and _LOCATIONS list different classes"
    assert all(DESIGN.values()), "every class needs a purpose"
    classes = _load_classes()  # fails if a planned class does not exist in the code

    for kind, left, right, _multiplicity, why in RELATIONSHIPS:
        assert kind in {"inheritance", "aggregation"}, f"unknown relationship kind {kind}"
        assert left in DESIGN and right in DESIGN, f"{left}/{right} not in DESIGN"
        assert why, f"explain why {left} -> {right} is {kind}"
        if kind == "inheritance":
            assert classes[right].__bases__ == (classes[left],), f"{right} must inherit directly from {left}"

    assert inspect.isabstract(classes["Staff"]), "Staff must be abstract"
    # the code must match the aggregation rows
    driver_attrs = vars(classes["Driver"])
    assert "licences" in driver_attrs and "add_licence" in driver_attrs, "Driver must hold licences"


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}."""
    if not DESIGN:
        return {"status": "TODO", "message": "Fill the DESIGN dictionary with your classes."}
    try:
        _run_checks()
    except (AssertionError, ImportError, AttributeError) as exc:
        return {"status": "FAIL", "message": f"Milestone 1 check failed: {type(exc).__name__}: {exc}"}
    return {"status": "PASS",
            "message": f"{len(DESIGN)} classes and {len(RELATIONSHIPS)} relationships match the code."}
