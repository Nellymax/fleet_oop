"""Staff and Licences - MILESTONE 4: Polymorphism and Flexible Behavior

WHAT THIS FILE DOES
  Shows one call behaving differently depending on the object it is made on.

THE POLYMORPHIC METHODS (declared on Staff in m2, overridden in m3)
  role_summary()               every role describes itself differently
  assignment_blockers(on)      Staff says "never"; Driver overrides it with the
                               real rules (Active status + a valid licence)
  can_be_assigned_vehicle(on)  built on assignment_blockers, so it is True only
                               for a Driver who passes those rules

THE CALLING CODE
  role_summaries() and assignable_staff() below loop over any mixed list of
  Staff. They never test the type (no isinstance, no if role == ...), so they
  keep working when a new kind of staff appears.

ADDING A NEW SUBCLASS WITHOUT CHANGING THE CALLING CODE
  TrainingInstructor (below) is a demonstration-only extra role. It is not part
  of the planned design. It only has to extend Staff and write role_summary();
  role_summaries() and assignable_staff() handle it unchanged.

PRESENTATION
  Run the live demo with:
      python -c "from project.staff_licences.m4_polymorphism import demo; demo()"

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""
from datetime import date, timedelta

from .m2_encapsulation import DrivingLicence, Staff, require_text
from .m3_inheritance import Dispatcher, Driver, Manager, Mechanic, SafetyOfficer

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "See the module docstring at the top of this file."


# --------------------------------------------------------------------------
# Calling code: works on ANY Staff, knows nothing about the concrete roles
# --------------------------------------------------------------------------
def role_summaries(staff_members):
    """One summary line per person, each written by that person's own class."""
    return [person.role_summary() for person in staff_members]


def assignable_staff(staff_members, on=None):
    """The people who may be given a vehicle on the date (default: today)."""
    return [person for person in staff_members if person.can_be_assigned_vehicle(on)]


# --------------------------------------------------------------------------
# A new role, added without touching anything above
# --------------------------------------------------------------------------
class TrainingInstructor(Staff):
    """Demonstration-only role: trains drivers on one course."""

    ROLE = "Training Instructor"

    def __init__(self, *staff_args, course, **staff_kwargs):
        super().__init__(*staff_args, **staff_kwargs)
        self._course = require_text(course, "course")

    @property
    def course(self):
        return self._course

    def role_summary(self):
        return f"Training Instructor {self.full_name} (#{self.staff_id}): teaches {self._course}"


# --------------------------------------------------------------------------
# Sample data for the demo and the check
# --------------------------------------------------------------------------
def sample_staff(today=None):
    """A mixed list: three drivers in different situations plus every other role."""
    today = date.today() if today is None else today
    hired = today - timedelta(days=900)

    def person(n):
        return dict(staff_id=n, phone=f"07001100{n:02d}", national_id=f"CM{n:04d}", hire_date=hired)

    good = DrivingLicence("UG-D-1001", "D", today - timedelta(days=700), today + timedelta(days=300))
    old = DrivingLicence("UG-D-1002", "D", today - timedelta(days=2000), today - timedelta(days=30))

    ok_driver = Driver(first_name="Amina", last_name="Nakato", licences=[good], **person(1))
    suspended_driver = Driver(first_name="Brian", last_name="Okello", licences=[good], **person(2))
    suspended_driver.suspend()
    expired_driver = Driver(first_name="Cissy", last_name="Namatovu", licences=[old], **person(3))
    return [
        ok_driver, suspended_driver, expired_driver,
        Mechanic(first_name="David", last_name="Mugisha", specialty="Brake systems", **person(4)),
        SafetyOfficer(first_name="Esther", last_name="Auma", certification_no="SO-2041", **person(5)),
        Dispatcher(first_name="Fred", last_name="Kato", **person(6)),
        Manager(first_name="Grace", last_name="Nabirye", **person(7)),
    ]


def demo():
    """Run live in the presentation: one method, many behaviours."""
    staff = sample_staff()

    print("=== 1. role_summary(): same call, a different answer per class ===")
    for line in role_summaries(staff):
        print("  ", line)

    print("\n=== 2. can_be_assigned_vehicle(): True only for a fit driver ===")
    for person in staff:
        blockers = person.assignment_blockers()
        verdict = "YES" if not blockers else "no  (" + "; ".join(blockers) + ")"
        print(f"   {person.role:<15} {person.full_name:<16} {verdict}")

    print("\n=== 3. A new subclass, with the calling code unchanged ===")
    staff.append(TrainingInstructor(staff_id=8, first_name="Hellen", last_name="Achieng",
                                    phone="0700110008", national_id="CM0008",
                                    hire_date=date.today() - timedelta(days=100),
                                    course="defensive driving"))
    print("  ", role_summaries(staff)[-1])
    print("   assignable now:", [p.full_name for p in assignable_staff(staff)])


# --------------------------------------------------------------------------
# Milestone check
# --------------------------------------------------------------------------
def _run_checks():
    staff = sample_staff()

    # one call, different behaviour per class
    lines = role_summaries(staff)
    assert len(lines) == len(staff) == len(set(lines)), "every summary must be different"
    for person, line in zip(staff, lines):
        assert person.role in line, f"summary of {person.role} must name its role"

    # only the driver who is Active AND holds a valid licence can get a vehicle
    assignable = assignable_staff(staff)
    assert [p.full_name for p in assignable] == ["Amina Nakato"], assignable
    assert not staff[1].can_be_assigned_vehicle(), "suspended driver must be blocked"
    assert not staff[2].can_be_assigned_vehicle(), "driver with expired licence must be blocked"

    # a new subclass works with the existing calling code, unchanged
    instructor = TrainingInstructor(staff_id=9, first_name="Ivan", last_name="Kiiza",
                                    phone="0700110009", national_id="CM0009",
                                    hire_date=date.today() - timedelta(days=50), course="first aid")
    extended = staff + [instructor]
    assert role_summaries(extended)[-1].startswith("Training Instructor")
    assert [p.full_name for p in assignable_staff(extended)] == ["Amina Nakato"]
    assert not instructor.can_be_assigned_vehicle()


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}."""
    try:
        _run_checks()
    except AssertionError as exc:
        return {"status": "FAIL", "message": f"Milestone 4 check failed: {exc}"}
    return {"status": "PASS",
            "message": "role_summary() and can_be_assigned_vehicle() vary by class; a new subclass needs no caller change."}
