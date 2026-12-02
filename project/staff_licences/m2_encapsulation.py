"""Staff and Licences - MILESTONE 2: Encapsulation and Abstraction

WHAT THIS FILE DOES
  Holds the two core classes of the module, DrivingLicence and Staff, plus the
  small validation helpers they share. The later milestones build on them.

ENCAPSULATION
  - Every attribute is private (_name). Outside code reads it through a
    read-only property, so `staff.phone = "x"` raises AttributeError.
  - The only way to change state is a method that validates first:
    DrivingLicence.renew(), Staff.rename(). Bad data raises ValueError and is
    never silently corrected (docs/assumptions.md, rule 7).
  - Validation rules: names, phone, national_id, licence_number and
    licence_class must not be empty; the phone must look like a phone number;
    national_id must be letters and digits only; hire_date cannot be in the
    future; expiry_date must be later than issue_date.

ABSTRACTION
  - Staff is an abstract class (abc.ABC). It cannot be instantiated, and every
    role MUST say how it describes itself (role_summary).
  - Callers only see a small interface: role, full_name, role_summary(),
    can_be_assigned_vehicle(). How a role decides that stays hidden.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""
import re
from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta

TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "See the module docstring at the top of this file."

_PHONE_PATTERN = re.compile(r"^\+?[0-9]{7,15}$")
_NATIONAL_ID_PATTERN = re.compile(r"^[A-Za-z0-9]+$")


# --------------------------------------------------------------------------
# Shared validation helpers (also reused by the subclasses in m3)
# --------------------------------------------------------------------------
def require_text(value, field):
    """Return the stripped text, or raise ValueError if it is not a non-empty string."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must not be empty")
    return value.strip()


def require_date(value, field):
    """Return the value if it is a real date (a datetime is not accepted)."""
    if not isinstance(value, date) or isinstance(value, datetime):
        raise ValueError(f"{field} must be a datetime.date")
    return value


def normalise_phone(phone):
    """Phone in comparison form: spaces and dashes removed ('+256 700-123456' -> '+256700123456')."""
    return re.sub(r"[\s\-]", "", phone)


def normalise_national_id(national_id):
    """National id in comparison form: upper case, so 'cm123' and 'CM123' are the same id."""
    return national_id.upper()


def require_phone(value, field="phone"):
    """Return the stripped phone, or raise ValueError if it is empty or not phone-like."""
    phone = require_text(value, field)
    if not _PHONE_PATTERN.match(normalise_phone(phone)):
        raise ValueError(f"{field} must be 7 to 15 digits, with an optional leading +")
    return phone


def require_national_id(value, field="national_id"):
    """Return the stripped national id, or raise ValueError if it is empty or has symbols."""
    national_id = require_text(value, field)
    if not _NATIONAL_ID_PATTERN.match(national_id):
        raise ValueError(f"{field} must contain only letters and digits")
    return national_id


# --------------------------------------------------------------------------
# DrivingLicence
# --------------------------------------------------------------------------
class DrivingLicence:
    """One driving licence. Immutable except for renew(), which extends the expiry."""

    def __init__(self, licence_number, licence_class, issue_date, expiry_date):
        self._licence_number = require_text(licence_number, "licence_number")
        self._licence_class = require_text(licence_class, "licence_class")
        self._issue_date = require_date(issue_date, "issue_date")
        expiry = require_date(expiry_date, "expiry_date")
        if expiry <= self._issue_date:
            raise ValueError("expiry_date must be later than issue_date")
        self._expiry_date = expiry

    @property
    def licence_number(self):
        return self._licence_number

    @property
    def licence_class(self):
        return self._licence_class

    @property
    def issue_date(self):
        return self._issue_date

    @property
    def expiry_date(self):
        return self._expiry_date

    def is_valid_on(self, on=None):
        """True from the issue date up to and including the expiry date (default: today)."""
        on = date.today() if on is None else require_date(on, "on")
        return self._issue_date <= on <= self._expiry_date

    def renew(self, new_expiry_date):
        """Move the expiry date later. It can never be moved earlier or kept the same."""
        new_expiry = require_date(new_expiry_date, "new_expiry_date")
        if new_expiry <= self._expiry_date:
            raise ValueError("a renewal must move expiry_date later than the current one")
        self._expiry_date = new_expiry

    def __repr__(self):
        return (f"DrivingLicence({self._licence_number!r}, class {self._licence_class}, "
                f"{self._issue_date} to {self._expiry_date})")


# --------------------------------------------------------------------------
# Staff (abstract base)
# --------------------------------------------------------------------------
class Staff(ABC):
    """A member of staff. Abstract: use a role such as Driver or Mechanic (m3)."""

    ROLE = "Staff"

    def __init__(self, staff_id, first_name, last_name, phone, national_id, hire_date):
        if isinstance(staff_id, bool) or not isinstance(staff_id, int) or staff_id <= 0:
            raise ValueError("staff_id must be a positive whole number")
        hire_date = require_date(hire_date, "hire_date")
        if hire_date > date.today():
            raise ValueError("hire_date cannot be in the future")
        self._staff_id = staff_id
        self._first_name = require_text(first_name, "first_name")
        self._last_name = require_text(last_name, "last_name")
        self._phone = require_phone(phone)
        self._national_id = require_national_id(national_id)
        self._hire_date = hire_date

    # ---- read-only access -------------------------------------------------
    @property
    def staff_id(self):
        return self._staff_id

    @property
    def first_name(self):
        return self._first_name

    @property
    def last_name(self):
        return self._last_name

    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    @property
    def phone(self):
        return self._phone

    @property
    def national_id(self):
        return self._national_id

    @property
    def hire_date(self):
        return self._hire_date

    @property
    def role(self):
        return self.ROLE

    # ---- controlled change ------------------------------------------------
    def rename(self, first_name, last_name):
        """Change the name. Both parts are checked before either is stored."""
        first = require_text(first_name, "first_name")
        last = require_text(last_name, "last_name")
        self._first_name, self._last_name = first, last

    def _change_phone(self, new_phone):
        """Protected. Use StaffRegistry.update_phone() (m5) so phone numbers stay unique."""
        self._phone = require_phone(new_phone)

    # ---- behaviour roles share or override ---------------------------------
    @abstractmethod
    def role_summary(self):
        """One line describing this person in their role. Every role must write its own."""

    def assignment_blockers(self, on=None):
        """Reasons this person cannot be given a vehicle on a date. Empty list means none.

        The default says no: only a role that is allowed to drive overrides this.
        """
        return [f"a {self.role} cannot be assigned a vehicle"]

    def can_be_assigned_vehicle(self, on=None):
        """True only when there is no reason against it (see assignment_blockers)."""
        return not self.assignment_blockers(on)

    def __repr__(self):
        return f"{type(self).__name__}(#{self._staff_id} {self.full_name})"


# --------------------------------------------------------------------------
# Milestone check
# --------------------------------------------------------------------------
class _ProbeStaff(Staff):
    """Smallest possible concrete Staff, only so check() can exercise the base class."""

    ROLE = "Probe"

    def role_summary(self):
        return f"Probe {self.full_name}"


def _raises(exc_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type:
        return True
    return False


def _run_checks():
    today = date.today()
    past = today - timedelta(days=400)
    good = dict(staff_id=1, first_name="Amina", last_name="Nakato", phone="+256 700 123456",
                national_id="CM90012345678A", hire_date=past)

    # abstraction: the base class cannot be created, a concrete role can
    assert _raises(TypeError, Staff, **good), "Staff must be abstract"
    probe = _ProbeStaff(**good)
    assert probe.full_name == "Amina Nakato" and probe.role == "Probe"
    assert probe.can_be_assigned_vehicle() is False, "default Staff must not get a vehicle"

    # encapsulation: private storage, read-only properties
    for name in ("phone", "national_id", "hire_date", "staff_id", "first_name"):
        assert _raises(AttributeError, setattr, probe, name, "x"), f"{name} must be read-only"
    assert "_phone" in vars(probe) and "phone" not in vars(probe)

    # validation: each bad value is rejected with ValueError
    bad_values = [
        dict(first_name="  "), dict(last_name=""), dict(phone=""), dict(phone="abc"),
        dict(national_id=""), dict(national_id="CM 123!"), dict(staff_id=0),
        dict(staff_id=True), dict(hire_date=today + timedelta(days=1)),
        dict(hire_date="2020-01-01"),
    ]
    for change in bad_values:
        assert _raises(ValueError, _ProbeStaff, **{**good, **change}), f"accepted {change}"

    # rename is all-or-nothing
    assert _raises(ValueError, probe.rename, "Zed", "")
    assert probe.full_name == "Amina Nakato"

    # licence rules
    issue = today - timedelta(days=200)
    expiry = today + timedelta(days=165)
    lic = DrivingLicence("L-1", "D", issue, expiry)
    assert lic.is_valid_on(today) and lic.is_valid_on(expiry) and lic.is_valid_on(issue)
    assert not lic.is_valid_on(expiry + timedelta(days=1))
    assert not lic.is_valid_on(issue - timedelta(days=1))
    assert _raises(ValueError, DrivingLicence, "L-2", "D", issue, issue), "expiry == issue"
    assert _raises(ValueError, DrivingLicence, "L-2", "D", issue, issue - timedelta(days=1))
    assert _raises(ValueError, DrivingLicence, "", "D", issue, expiry)
    assert _raises(ValueError, DrivingLicence, "L-2", " ", issue, expiry)
    assert _raises(AttributeError, setattr, lic, "expiry_date", expiry)
    assert _raises(ValueError, lic.renew, expiry), "renewal must move expiry later"
    lic.renew(expiry + timedelta(days=365))
    assert lic.expiry_date == expiry + timedelta(days=365)


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}."""
    try:
        _run_checks()
    except AssertionError as exc:
        return {"status": "FAIL", "message": f"Milestone 2 check failed: {exc}"}
    return {"status": "PASS",
            "message": "Staff is abstract; attributes are private and read-only; bad data is rejected."}
