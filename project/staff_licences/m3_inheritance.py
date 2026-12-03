"""Staff and Licences - MILESTONE 3: Inheritance and Code Reusability

WHAT THIS FILE DOES
  Builds the role classes on top of the abstract Staff from m2:

      Staff  <|--  Driver, Mechanic, SafetyOfficer, Dispatcher, Manager

REUSE
  - Staff (m2) holds everything shared: id, names, phone, national_id,
    hire_date, validation, rename(), full_name and the vehicle-assignment
    rule can_be_assigned_vehicle(). The subclasses never repeat any of it.
  - Each subclass calls super().__init__() and then adds only what is new:
        Driver        employment_status + licences
        Mechanic      specialty
        SafetyOfficer certification_no
        Dispatcher    nothing new (its own role_summary only)
        Manager       nothing new (its own role_summary only)
  - Validation of the new fields reuses require_text() from m2.

DESIGN RISK AND HOW IT IS AVOIDED  (also written up in docs/staff_licences.md)
  Risk: a deep hierarchy and a fragile base class (a change in Staff silently
  breaks every subclass). The hierarchy here is ONE level deep, Staff keeps
  its data private so subclasses go through its public interface, and
  DrivingLicence is held by a Driver (composition / aggregation), not
  inherited, because a driver HAS licences, it is not one.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""
from datetime import date, timedelta

from .m2_encapsulation import DrivingLicence, Staff, require_date, require_text

TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "See the module docstring at the top of this file."

ACTIVE = "Active"
SUSPENDED = "Suspended"
RETIRED = "Retired"
EMPLOYMENT_STATUSES = (ACTIVE, SUSPENDED, RETIRED)

# Which status may follow which. Retired is final: nothing leaves it.
ALLOWED_TRANSITIONS = {
    ACTIVE: (SUSPENDED, RETIRED),
    SUSPENDED: (ACTIVE, RETIRED),
    RETIRED: (),
}


class Driver(Staff):
    """A driver: a Staff member who also has an employment status and driving licences."""

    ROLE = "Driver"

    def __init__(self, *staff_args, employment_status=ACTIVE, licences=(), **staff_kwargs):
        super().__init__(*staff_args, **staff_kwargs)
        if employment_status not in EMPLOYMENT_STATUSES:
            raise ValueError(f"employment_status must be one of {EMPLOYMENT_STATUSES}")
        self._employment_status = employment_status
        self._licences = []
        for licence in licences:
            self.add_licence(licence)

    # ---- employment status ------------------------------------------------
    @property
    def employment_status(self):
        return self._employment_status

    def _move_to(self, new_status):
        if new_status not in ALLOWED_TRANSITIONS[self._employment_status]:
            raise ValueError(f"cannot change status from {self._employment_status} to {new_status}")
        self._employment_status = new_status

    def suspend(self):
        self._move_to(SUSPENDED)

    def reinstate(self):
        self._move_to(ACTIVE)

    def retire(self):
        self._move_to(RETIRED)

    # ---- licences (the driver owns the list, outsiders only get a copy) ----
    @property
    def licences(self):
        return tuple(self._licences)

    def add_licence(self, licence):
        if not isinstance(licence, DrivingLicence):
            raise ValueError("licence must be a DrivingLicence")
        number = licence.licence_number.upper()
        if any(held.licence_number.upper() == number for held in self._licences):
            raise ValueError(f"licence {licence.licence_number} is already held by this driver")
        self._licences.append(licence)

    def valid_licences(self, on=None):
        on = date.today() if on is None else require_date(on, "on")
        return tuple(lic for lic in self._licences if lic.is_valid_on(on))

    def has_valid_licence(self, on=None):
        return bool(self.valid_licences(on))

    # ---- overrides of the Staff behaviour -----------------------------------
    def assignment_blockers(self, on=None):
        reasons = []
        if self._employment_status != ACTIVE:
            reasons.append(f"driver is {self._employment_status}")
        if not self.has_valid_licence(on):
            reasons.append("driver has no valid, unexpired licence")
        return reasons

    def role_summary(self):
        valid = len(self.valid_licences())
        return (f"Driver {self.full_name} (#{self.staff_id}): {self._employment_status}, "
                f"{valid} valid licence(s) of {len(self._licences)}")


class Mechanic(Staff):
    """A mechanic: Staff plus a specialty."""

    ROLE = "Mechanic"

    def __init__(self, *staff_args, specialty, **staff_kwargs):
        super().__init__(*staff_args, **staff_kwargs)
        self._specialty = require_text(specialty, "specialty")

    @property
    def specialty(self):
        return self._specialty

    def role_summary(self):
        return f"Mechanic {self.full_name} (#{self.staff_id}): specialises in {self._specialty}"


class SafetyOfficer(Staff):
    """A safety officer: Staff plus a certification number."""

    ROLE = "Safety Officer"

    def __init__(self, *staff_args, certification_no, **staff_kwargs):
        super().__init__(*staff_args, **staff_kwargs)
        self._certification_no = require_text(certification_no, "certification_no")

    @property
    def certification_no(self):
        return self._certification_no

    def role_summary(self):
        return (f"Safety Officer {self.full_name} (#{self.staff_id}): "
                f"certified, no. {self._certification_no}")


class Dispatcher(Staff):
    """A dispatcher: nothing to add to Staff except how it describes itself."""

    ROLE = "Dispatcher"

    def role_summary(self):
        return f"Dispatcher {self.full_name} (#{self.staff_id}): schedules trips and drivers"


class Manager(Staff):
    """A manager: nothing to add to Staff except how it describes itself."""

    ROLE = "Manager"

    def role_summary(self):
        return f"Manager {self.full_name} (#{self.staff_id}): oversees fleet operations"


ROLE_CLASSES = (Driver, Mechanic, SafetyOfficer, Dispatcher, Manager)


# --------------------------------------------------------------------------
# Milestone check
# --------------------------------------------------------------------------
def _raises(exc_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type:
        return True
    return False


def _run_checks():
    today = date.today()
    base = dict(first_name="Amina", last_name="Nakato", hire_date=today - timedelta(days=400))
    lic = DrivingLicence("L-1", "D", today - timedelta(days=100), today + timedelta(days=100))

    # the hierarchy is one level deep and every role really is a Staff
    for cls in ROLE_CLASSES:
        assert cls.__bases__ == (Staff,), f"{cls.__name__} must inherit directly from Staff"
        assert issubclass(cls, Staff)

    # reuse: shared data is NOT redefined in the subclasses
    shared = ("staff_id", "first_name", "last_name", "phone", "national_id", "hire_date",
              "full_name", "rename", "can_be_assigned_vehicle")
    for cls in ROLE_CLASSES:
        for name in shared:
            assert name not in vars(cls), f"{cls.__name__} repeats {name} instead of reusing it"

    # each subclass adds only its own attribute and reuses the base constructor
    driver = Driver(1, phone="0700111222", national_id="CM1", licences=[lic], **base)
    mech = Mechanic(2, phone="0700111223", national_id="CM2", specialty="Brakes", **base)
    officer = SafetyOfficer(3, phone="0700111224", national_id="CM3", certification_no="SO-77", **base)
    dispatcher = Dispatcher(4, phone="0700111225", national_id="CM4", **base)
    manager = Manager(5, phone="0700111226", national_id="CM5", **base)
    assert driver.full_name == mech.full_name == "Amina Nakato"  # reused from Staff
    assert driver.employment_status == ACTIVE and driver.licences == (lic,)
    assert mech.specialty == "Brakes" and officer.certification_no == "SO-77"
    assert dispatcher.role == "Dispatcher" and manager.role == "Manager"

    # new fields are validated too
    assert _raises(ValueError, Mechanic, 9, phone="0700111229", national_id="CM9", specialty=" ", **base)
    assert _raises(ValueError, SafetyOfficer, 9, phone="0700111229", national_id="CM9",
                   certification_no="", **base)
    assert _raises(ValueError, Driver, 9, phone="0700111229", national_id="CM9",
                   employment_status="Fired", **base)

    # composition: the driver's licence list cannot be changed from outside
    assert isinstance(driver.licences, tuple)
    assert _raises(ValueError, driver.add_licence, lic), "same licence twice"
    assert _raises(ValueError, driver.add_licence, "L-9"), "not a DrivingLicence"
    assert _raises(AttributeError, setattr, driver, "employment_status", SUSPENDED)


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}."""
    try:
        _run_checks()
    except AssertionError as exc:
        return {"status": "FAIL", "message": f"Milestone 3 check failed: {exc}"}
    return {"status": "PASS",
            "message": "5 roles inherit one level from Staff; shared code reused; licences held by composition."}
