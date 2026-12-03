"""Staff and Licences - MILESTONE 5: Testing, Data Integrity and Presentation

WHAT THIS FILE DOES
  StaffRegistry is the one place that holds the staff of the company, and it
  enforces the rules that need to look at MORE than one person:

    1. staff_id, phone and national_id are unique (phones are compared with
       spaces and dashes removed, national ids ignoring upper/lower case).
    2. A failed add() or update_phone() changes nothing (all-or-nothing).
    3. A driver can be assigned a vehicle only if Active AND holding a valid,
       unexpired licence. require_assignable() is what the vehicle module's
       caller (main.py or a UI) uses; it never imports this module itself, it
       only receives a plain staff_id.

  Rules about ONE object live in the classes themselves (m2 and m3):
    - no empty names, phone, national_id, licence_number or licence_class
    - expiry_date later than issue_date; a renewal can only move expiry later
    - hire_date not in the future; staff_id positive
    - status changes: Active <-> Suspended, either -> Retired, and
      Retired -> anything is rejected (illegal Retired -> Active)

TESTS
  tests/test_staff_licences.py tries to break every rule above.
  Run:  pytest tests/test_staff_licences.py     and     python main.py --module staff_licences -v

PRESENTATION NOTES (2-3 minutes) are in docs/staff_licences.md, Milestone 5.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""
from datetime import date, timedelta

from .m2_encapsulation import (DrivingLicence, Staff, normalise_national_id, normalise_phone,
                               require_phone)
from .m3_inheritance import ACTIVE, RETIRED, Driver, Mechanic

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "See the module docstring at the top of this file."


class DuplicateStaffError(ValueError):
    """A staff_id, phone or national_id is already used by someone else."""


class AssignmentNotAllowed(ValueError):
    """The person may not be given a vehicle (the message says why)."""


class StaffRegistry:
    """All staff of the company, with the cross-person integrity rules enforced."""

    def __init__(self):
        self._by_id = {}
        self._id_by_phone = {}
        self._id_by_national_id = {}

    # ---- adding and finding ------------------------------------------------
    def add(self, staff):
        if not isinstance(staff, Staff):
            raise ValueError("only Staff objects can be added")
        phone_key = normalise_phone(staff.phone)
        nid_key = normalise_national_id(staff.national_id)
        if staff.staff_id in self._by_id:
            raise DuplicateStaffError(f"staff_id {staff.staff_id} is already registered")
        if phone_key in self._id_by_phone:
            raise DuplicateStaffError(f"phone {staff.phone} is already used by another staff member")
        if nid_key in self._id_by_national_id:
            raise DuplicateStaffError(f"national_id {staff.national_id} is already registered")
        # every check passed, only now change anything
        self._by_id[staff.staff_id] = staff
        self._id_by_phone[phone_key] = staff.staff_id
        self._id_by_national_id[nid_key] = staff.staff_id

    def get(self, staff_id):
        try:
            return self._by_id[staff_id]
        except KeyError:
            raise KeyError(f"no staff member with id {staff_id}") from None

    def __contains__(self, staff_id):
        return staff_id in self._by_id

    def __len__(self):
        return len(self._by_id)

    def __iter__(self):
        return iter(list(self._by_id.values()))

    # ---- changing a phone without breaking uniqueness ----------------------
    def update_phone(self, staff_id, new_phone):
        staff = self.get(staff_id)
        new_phone = require_phone(new_phone)
        new_key = normalise_phone(new_phone)
        owner = self._id_by_phone.get(new_key)
        if owner is not None and owner != staff_id:
            raise DuplicateStaffError(f"phone {new_phone} is already used by another staff member")
        old_key = normalise_phone(staff.phone)
        staff._change_phone(new_phone)
        del self._id_by_phone[old_key]
        self._id_by_phone[new_key] = staff_id

    # ---- vehicle assignment rule ---------------------------------------------
    def require_assignable(self, staff_id, on=None):
        """Return the staff member, or raise AssignmentNotAllowed saying why not."""
        staff = self.get(staff_id)
        blockers = staff.assignment_blockers(on)
        if blockers:
            raise AssignmentNotAllowed(f"{staff.full_name} cannot be assigned a vehicle: "
                                       + "; ".join(blockers))
        return staff

    def assignable_drivers(self, on=None):
        return [s for s in self if isinstance(s, Driver) and s.can_be_assigned_vehicle(on)]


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
    hired = today - timedelta(days=500)
    lic = DrivingLicence("L-1", "D", today - timedelta(days=100), today + timedelta(days=100))

    def driver(n, **extra):
        return Driver(n, first_name="Amina", last_name=f"Driver{n}", phone=f"07001000{n:02d}",
                      national_id=f"CM{n:04d}", hire_date=hired, **extra)

    registry = StaffRegistry()
    first = driver(1, licences=[lic])
    registry.add(first)

    # uniqueness: id, phone (even formatted differently), national id (even other case)
    assert _raises(DuplicateStaffError, registry.add, driver(1))
    clone_phone = Driver(2, first_name="B", last_name="B", phone="0700 100-001",
                         national_id="CM0002", hire_date=hired)
    assert _raises(DuplicateStaffError, registry.add, clone_phone)
    clone_nid = Driver(3, first_name="B", last_name="B", phone="0700100003",
                       national_id="cm0001", hire_date=hired)
    assert _raises(DuplicateStaffError, registry.add, clone_nid)
    assert len(registry) == 1, "a rejected add must change nothing"
    assert _raises(ValueError, registry.add, "not staff")

    # phone update keeps uniqueness and all-or-nothing
    registry.add(Mechanic(4, first_name="D", last_name="M", phone="0700100004",
                          national_id="CM0004", hire_date=hired, specialty="Brakes"))
    assert _raises(DuplicateStaffError, registry.update_phone, 4, "0700100001")
    assert registry.get(4).phone == "0700100004"
    registry.update_phone(4, "0700100099")
    assert _raises(DuplicateStaffError, registry.add,
                   Driver(6, first_name="E", last_name="E", phone="0700100099",
                          national_id="CM0006", hire_date=hired))

    # status rules: Retired is final, illegal moves are rejected
    d = driver(7)
    d.retire()
    for move in (d.reinstate, d.suspend, d.retire):
        assert _raises(ValueError, move), "nothing may leave Retired"
    assert d.employment_status == RETIRED
    s = driver(8)
    s.suspend()
    assert _raises(ValueError, s.suspend), "Suspended -> Suspended"
    s.reinstate()
    assert s.employment_status == ACTIVE

    # assignment rule: Active + valid licence only
    assert registry.require_assignable(1) is first
    first.suspend()
    assert _raises(AssignmentNotAllowed, registry.require_assignable, 1)
    first.reinstate()
    assert registry.require_assignable(1) is first
    assert _raises(AssignmentNotAllowed, registry.require_assignable, 1, today + timedelta(days=101))
    assert _raises(AssignmentNotAllowed, registry.require_assignable, 4), "a mechanic is not a driver"
    assert _raises(KeyError, registry.require_assignable, 404)
    assert registry.assignable_drivers() == [first]


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}."""
    try:
        _run_checks()
    except AssertionError as exc:
        return {"status": "FAIL", "message": f"Milestone 5 check failed: {exc}"}
    return {"status": "PASS",
            "message": "Uniqueness, status changes and vehicle-assignment rules all enforced."}
