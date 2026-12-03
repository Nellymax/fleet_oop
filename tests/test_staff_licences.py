"""Tests for the Staff and Licences module (owner: Member 1).

The first block checks the module structure. Everything after it tries to BREAK
the rules of each milestone and confirms the bad input is rejected.
All dates are fixed (or passed with on=) so the tests give the same result any day.
"""
import importlib
import pathlib
from datetime import date

import pytest

from project.staff_licences.m2_encapsulation import DrivingLicence, Staff
from project.staff_licences.m3_inheritance import (Dispatcher, Driver, Manager, Mechanic,
                                                   SafetyOfficer)
from project.staff_licences.m4_polymorphism import (TrainingInstructor, assignable_staff,
                                                    role_summaries)
from project.staff_licences.m5_integrity import (AssignmentNotAllowed, DuplicateStaffError,
                                                 StaffRegistry)

PKG = "project.staff_licences"
SIBLINGS = ["staff_licences", "vehicles_assignments", "trips_routes",
            "maintenance_inspections", "incidents_fuel_audit"]


@pytest.fixture(scope="module")
def mod():
    return importlib.import_module(PKG)


def test_module_metadata(mod):
    assert mod.MODULE_NAME == "staff_licences"
    assert mod.MODULE_TITLE
    assert mod.OWNER


def test_all_five_milestones_are_mapped(mod):
    mapping = mod.milestone_map()
    assert sorted(mapping) == [1, 2, 3, 4, 5]
    for number, (title, path) in mapping.items():
        assert title
        assert pathlib.Path(path).exists(), f"missing file for milestone {number}: {path}"


@pytest.mark.parametrize("number", [1, 2, 3, 4, 5])
def test_milestone_file_has_contract(mod, number):
    ms = mod.load_milestone(number)
    assert ms.TITLE
    assert callable(ms.check)


@pytest.mark.parametrize("number", [1, 2, 3, 4, 5])
def test_milestone_check_passes(mod, number):
    result = mod.run_milestone(number)
    assert result["status"] == "PASS", result["message"]


def test_run_all_returns_five_results(mod):
    results = mod.run_all()
    assert [r["milestone"] for r in results] == [1, 2, 3, 4, 5]


def test_module_is_independent():
    """No file in this module may import a sibling module."""
    folder = pathlib.Path("project") / "staff_licences"
    others = [s for s in SIBLINGS if s != "staff_licences"]
    for py in folder.glob("*.py"):
        text = py.read_text(encoding="utf-8")
        for other in others:
            assert f"project.{other}" not in text, f"{py} imports {other}"
            assert f"from {other}" not in text, f"{py} imports {other}"


# ---------------------------------------------------------------------------
# Helpers: fixed dates, so no test depends on today's date
# ---------------------------------------------------------------------------
HIRED = date(2020, 1, 15)
ON = date(2026, 12, 2)  # the day we ask "is this licence valid?"


def person(n=1, **override):
    """Valid keyword arguments for any Staff subclass; override one to break it."""
    data = dict(staff_id=n, first_name="Amina", last_name="Nakato", phone=f"07001000{n:02d}",
                national_id=f"CM{n:04d}", hire_date=HIRED)
    data.update(override)
    return data


def licence(number="L-1", cls="D", issue=date(2024, 1, 1), expiry=date(2027, 1, 1)):
    return DrivingLicence(number, cls, issue, expiry)


def driver(n=1, licences=None, **override):
    return Driver(licences=[licence()] if licences is None else licences, **person(n, **override))


# ---------------------------------------------------------------------------
# Milestone 2: encapsulation and abstraction
# ---------------------------------------------------------------------------
class TestLicenceValidation:
    def test_valid_licence(self):
        lic = licence()
        assert (lic.licence_number, lic.licence_class) == ("L-1", "D")

    @pytest.mark.parametrize("number", ["", "   ", None, 12])
    def test_rejects_empty_licence_number(self, number):
        with pytest.raises(ValueError):
            DrivingLicence(number, "D", date(2024, 1, 1), date(2027, 1, 1))

    @pytest.mark.parametrize("cls", ["", "  ", None])
    def test_rejects_empty_licence_class(self, cls):
        with pytest.raises(ValueError):
            DrivingLicence("L-1", cls, date(2024, 1, 1), date(2027, 1, 1))

    def test_expiry_must_be_later_than_issue(self):
        with pytest.raises(ValueError, match="later than issue_date"):
            DrivingLicence("L-1", "D", date(2024, 1, 1), date(2023, 12, 31))

    def test_expiry_equal_to_issue_is_rejected(self):
        with pytest.raises(ValueError):
            DrivingLicence("L-1", "D", date(2024, 1, 1), date(2024, 1, 1))

    @pytest.mark.parametrize("bad", ["2024-01-01", None, 20240101])
    def test_dates_must_be_dates(self, bad):
        with pytest.raises(ValueError):
            DrivingLicence("L-1", "D", bad, date(2027, 1, 1))

    def test_validity_window_includes_both_end_days(self):
        lic = licence()
        assert lic.is_valid_on(date(2024, 1, 1))
        assert lic.is_valid_on(date(2027, 1, 1))
        assert not lic.is_valid_on(date(2023, 12, 31))
        assert not lic.is_valid_on(date(2027, 1, 2))

    def test_attributes_are_read_only(self):
        lic = licence()
        with pytest.raises(AttributeError):
            lic.expiry_date = date(2030, 1, 1)

    def test_renewal_moves_expiry_later(self):
        lic = licence()
        lic.renew(date(2030, 1, 1))
        assert lic.expiry_date == date(2030, 1, 1)

    @pytest.mark.parametrize("new_expiry", [date(2027, 1, 1), date(2026, 1, 1)])
    def test_renewal_cannot_keep_or_shorten_expiry(self, new_expiry):
        lic = licence()
        with pytest.raises(ValueError):
            lic.renew(new_expiry)
        assert lic.expiry_date == date(2027, 1, 1)


class TestStaffValidation:
    @pytest.mark.parametrize("field", ["first_name", "last_name", "phone", "national_id"])
    @pytest.mark.parametrize("empty", ["", "   ", None])
    def test_rejects_empty_text(self, field, empty):
        with pytest.raises(ValueError):
            Dispatcher(**person(**{field: empty}))

    @pytest.mark.parametrize("phone", ["abc", "123", "+256-70x-123456", "1" * 16])
    def test_rejects_things_that_are_not_phone_numbers(self, phone):
        with pytest.raises(ValueError):
            Dispatcher(**person(phone=phone))

    @pytest.mark.parametrize("phone", ["0700123456", "+256 700 123456", "0700-123-456"])
    def test_accepts_common_phone_formats(self, phone):
        assert Dispatcher(**person(phone=phone)).phone == phone

    def test_rejects_symbols_in_national_id(self):
        with pytest.raises(ValueError):
            Dispatcher(**person(national_id="CM 12-34"))

    @pytest.mark.parametrize("staff_id", [0, -1, "1", 1.5, None, True])
    def test_staff_id_must_be_a_positive_whole_number(self, staff_id):
        with pytest.raises(ValueError):
            Dispatcher(**person(staff_id=staff_id))

    def test_hire_date_cannot_be_in_the_future(self):
        with pytest.raises(ValueError, match="future"):
            Dispatcher(**person(hire_date=date(2999, 1, 1)))

    def test_hire_date_must_be_a_date(self):
        with pytest.raises(ValueError):
            Dispatcher(**person(hire_date="2020-01-15"))


class TestEncapsulation:
    @pytest.mark.parametrize("name", ["staff_id", "first_name", "last_name", "phone",
                                      "national_id", "hire_date", "role", "full_name"])
    def test_public_attributes_are_read_only(self, name):
        with pytest.raises(AttributeError):
            setattr(Dispatcher(**person()), name, "changed")

    def test_data_is_stored_privately(self):
        d = Dispatcher(**person())
        assert d._phone == d.phone and d._national_id == d.national_id
        assert "phone" not in vars(d)

    def test_rename_changes_both_names(self):
        d = Dispatcher(**person())
        d.rename("Zainab", "Auma")
        assert d.full_name == "Zainab Auma"

    def test_rename_with_a_bad_part_changes_nothing(self):
        d = Dispatcher(**person())
        with pytest.raises(ValueError):
            d.rename("Zainab", "")
        assert d.full_name == "Amina Nakato"


class TestAbstraction:
    def test_staff_cannot_be_created_directly(self):
        with pytest.raises(TypeError):
            Staff(**person())

    def test_a_role_without_role_summary_cannot_be_created(self):
        class Lazy(Staff):
            pass

        with pytest.raises(TypeError):
            Lazy(**person())


# ---------------------------------------------------------------------------
# Milestone 3: inheritance and reuse
# ---------------------------------------------------------------------------
ROLES = [Driver, Mechanic, SafetyOfficer, Dispatcher, Manager]


class TestInheritance:
    @pytest.mark.parametrize("cls", ROLES)
    def test_every_role_is_a_staff_one_level_deep(self, cls):
        assert cls.__bases__ == (Staff,)

    def test_roles_reuse_the_base_constructor_and_properties(self):
        mech = Mechanic(specialty="Brakes", **person())
        assert (mech.staff_id, mech.full_name, mech.hire_date) == (1, "Amina Nakato", HIRED)
        assert mech.specialty == "Brakes"

    def test_subclass_fields_are_validated(self):
        with pytest.raises(ValueError):
            Mechanic(specialty=" ", **person())
        with pytest.raises(ValueError):
            SafetyOfficer(certification_no="", **person())

    def test_subclass_still_gets_the_base_validation(self):
        with pytest.raises(ValueError):
            Mechanic(specialty="Brakes", **person(first_name=""))

    def test_driver_holds_licences_by_composition(self):
        d = driver(licences=[licence("L-1"), licence("L-2", "B")])
        assert [lic.licence_number for lic in d.licences] == ["L-1", "L-2"]

    def test_licence_list_cannot_be_changed_from_outside(self):
        d = driver()
        assert isinstance(d.licences, tuple)  # a copy, so outsiders cannot append or remove
        with pytest.raises(AttributeError):
            d.licences = ()

    def test_same_licence_number_twice_is_rejected(self):
        d = driver(licences=[licence("L-1")])
        with pytest.raises(ValueError):
            d.add_licence(licence("l-1"))
        assert len(d.licences) == 1

    def test_only_driving_licences_can_be_added(self):
        with pytest.raises(ValueError):
            driver().add_licence("L-9")

    def test_driver_status_must_be_known(self):
        with pytest.raises(ValueError):
            Driver(employment_status="Fired", **person())

    def test_new_driver_is_active_by_default(self):
        assert Driver(**person()).employment_status == "Active"


# ---------------------------------------------------------------------------
# Milestone 4: polymorphism
# ---------------------------------------------------------------------------
class TestPolymorphism:
    def mixed(self):
        return [
            driver(1),
            Mechanic(specialty="Brakes", **person(2)),
            SafetyOfficer(certification_no="SO-1", **person(3)),
            Dispatcher(**person(4)),
            Manager(**person(5)),
        ]

    def test_each_role_summarises_itself_differently(self):
        lines = role_summaries(self.mixed())
        assert len(set(lines)) == 5
        assert lines[1].startswith("Mechanic") and "Brakes" in lines[1]
        assert lines[2].startswith("Safety Officer") and "SO-1" in lines[2]

    def test_only_a_driver_can_be_assigned_a_vehicle(self):
        staff = self.mixed()
        assert [s.can_be_assigned_vehicle(ON) for s in staff] == [True, False, False, False, False]

    def test_a_new_subclass_needs_no_change_to_the_calling_code(self):
        teacher = TrainingInstructor(course="first aid", **person(6))
        staff = self.mixed() + [teacher]
        assert role_summaries(staff)[-1].startswith("Training Instructor")
        assert assignable_staff(staff, ON) == [staff[0]]

    def test_new_subclass_must_still_provide_its_own_summary(self):
        with pytest.raises(TypeError):
            type("Broken", (Staff,), {})(**person())


# ---------------------------------------------------------------------------
# Milestone 5: data integrity
# ---------------------------------------------------------------------------
class TestEmploymentStatus:
    def test_active_to_suspended_and_back(self):
        d = driver()
        d.suspend()
        assert d.employment_status == "Suspended"
        d.reinstate()
        assert d.employment_status == "Active"

    @pytest.mark.parametrize("first_move", ["retire", "suspend_then_retire"])
    def test_retired_is_final(self, first_move):
        d = driver()
        if first_move == "suspend_then_retire":
            d.suspend()
        d.retire()
        for move in (d.reinstate, d.suspend, d.retire):
            with pytest.raises(ValueError):
                move()
        assert d.employment_status == "Retired"

    def test_cannot_suspend_twice_or_reinstate_an_active_driver(self):
        d = driver()
        with pytest.raises(ValueError):
            d.reinstate()
        d.suspend()
        with pytest.raises(ValueError):
            d.suspend()

    def test_status_cannot_be_assigned_directly(self):
        with pytest.raises(AttributeError):
            driver().employment_status = "Retired"


class TestVehicleAssignmentRule:
    def test_active_driver_with_valid_licence_is_allowed(self):
        assert driver().can_be_assigned_vehicle(ON)

    def test_suspended_driver_is_blocked(self):
        d = driver()
        d.suspend()
        assert not d.can_be_assigned_vehicle(ON)
        assert "Suspended" in d.assignment_blockers(ON)[0]

    def test_retired_driver_is_blocked(self):
        d = driver()
        d.retire()
        assert not d.can_be_assigned_vehicle(ON)

    def test_driver_without_licences_is_blocked(self):
        assert not driver(licences=[]).can_be_assigned_vehicle(ON)

    def test_expired_licence_is_blocked(self):
        assert not driver().can_be_assigned_vehicle(date(2027, 1, 2))

    def test_licence_not_yet_valid_is_blocked(self):
        assert not driver().can_be_assigned_vehicle(date(2023, 12, 31))

    def test_last_day_of_the_licence_is_still_allowed(self):
        assert driver().can_be_assigned_vehicle(date(2027, 1, 1))

    def test_one_valid_licence_among_expired_ones_is_enough(self):
        old = licence("L-OLD", issue=date(2010, 1, 1), expiry=date(2015, 1, 1))
        assert driver(licences=[old, licence("L-NEW")]).can_be_assigned_vehicle(ON)

    def test_renewing_an_expired_licence_unblocks_the_driver(self):
        old = licence("L-OLD", issue=date(2010, 1, 1), expiry=date(2015, 1, 1))
        d = driver(licences=[old])
        assert not d.can_be_assigned_vehicle(ON)
        old.renew(date(2030, 1, 1))
        assert d.can_be_assigned_vehicle(ON)

    def test_blockers_list_every_reason(self):
        d = driver(licences=[])
        d.suspend()
        assert len(d.assignment_blockers(ON)) == 2


class TestStaffRegistry:
    def test_add_and_find(self):
        reg = StaffRegistry()
        d = driver(1)
        reg.add(d)
        assert reg.get(1) is d and 1 in reg and len(reg) == 1

    def test_unknown_id_is_rejected(self):
        with pytest.raises(KeyError):
            StaffRegistry().get(99)

    def test_only_staff_can_be_added(self):
        with pytest.raises(ValueError):
            StaffRegistry().add("Amina")

    def test_duplicate_staff_id_is_rejected(self):
        reg = StaffRegistry()
        reg.add(driver(1))
        with pytest.raises(DuplicateStaffError, match="staff_id"):
            reg.add(Dispatcher(**person(1, phone="0711111111", national_id="CMX")))

    def test_duplicate_phone_is_rejected(self):
        reg = StaffRegistry()
        reg.add(driver(1))
        with pytest.raises(DuplicateStaffError, match="phone"):
            reg.add(Dispatcher(**person(2, phone="0700100001")))

    def test_same_phone_written_differently_is_still_a_duplicate(self):
        reg = StaffRegistry()
        reg.add(Dispatcher(**person(1, phone="+256700123456")))
        with pytest.raises(DuplicateStaffError):
            reg.add(Dispatcher(**person(2, phone="+256 700-123 456")))

    def test_duplicate_national_id_is_rejected_whatever_the_case(self):
        reg = StaffRegistry()
        reg.add(Dispatcher(**person(1, national_id="CM90012345")))
        with pytest.raises(DuplicateStaffError, match="national_id"):
            reg.add(Dispatcher(**person(2, national_id="cm90012345")))

    def test_a_rejected_add_changes_nothing(self):
        reg = StaffRegistry()
        reg.add(driver(1))
        with pytest.raises(DuplicateStaffError):
            reg.add(Dispatcher(**person(2, phone="0700100001")))  # bad phone, fresh id and nid
        assert len(reg) == 1 and 2 not in reg
        reg.add(Dispatcher(**person(2)))  # the fresh id and national id were not used up

    def test_update_phone_frees_the_old_number_and_takes_the_new_one(self):
        reg = StaffRegistry()
        reg.add(Dispatcher(**person(1)))
        reg.update_phone(1, "0788888888")
        assert reg.get(1).phone == "0788888888"
        reg.add(Dispatcher(**person(2, phone="0700100001")))  # the old number is free again
        with pytest.raises(DuplicateStaffError):
            reg.add(Dispatcher(**person(3, phone="0788888888")))

    def test_update_phone_to_a_number_in_use_is_rejected(self):
        reg = StaffRegistry()
        reg.add(Dispatcher(**person(1)))
        reg.add(Dispatcher(**person(2)))
        with pytest.raises(DuplicateStaffError):
            reg.update_phone(2, "0700100001")
        assert reg.get(2).phone == "0700100002"

    def test_update_phone_rejects_a_bad_number(self):
        reg = StaffRegistry()
        reg.add(Dispatcher(**person(1)))
        with pytest.raises(ValueError):
            reg.update_phone(1, "not a phone")
        assert reg.get(1).phone == "0700100001"

    def test_require_assignable_returns_a_fit_driver(self):
        reg = StaffRegistry()
        d = driver(1)
        reg.add(d)
        assert reg.require_assignable(1, ON) is d

    def test_require_assignable_blocks_suspended_retired_expired_and_non_drivers(self):
        reg = StaffRegistry()
        suspended, retired = driver(1), driver(2)
        suspended.suspend()
        retired.retire()
        for member in (suspended, retired, driver(3, licences=[]), Mechanic(specialty="x", **person(4))):
            reg.add(member)
        for staff_id in (1, 2, 3, 4):
            with pytest.raises(AssignmentNotAllowed):
                reg.require_assignable(staff_id, ON)
        with pytest.raises(AssignmentNotAllowed, match="no valid, unexpired licence"):
            reg.require_assignable(3, ON)

    def test_assignment_rule_follows_the_date(self):
        reg = StaffRegistry()
        reg.add(driver(1))
        assert reg.require_assignable(1, date(2026, 6, 1))
        with pytest.raises(AssignmentNotAllowed):
            reg.require_assignable(1, date(2027, 6, 1))

    def test_require_assignable_unknown_id(self):
        with pytest.raises(KeyError):
            StaffRegistry().require_assignable(5, ON)

    def test_assignable_drivers_lists_only_fit_drivers(self):
        reg = StaffRegistry()
        fit, suspended = driver(1), driver(2)
        suspended.suspend()
        for member in (fit, suspended, driver(3, licences=[]), Dispatcher(**person(4))):
            reg.add(member)
        assert reg.assignable_drivers(ON) == [fit]


# ---------------------------------------------------------------------------
# Milestone 1: the plan matches the code
# ---------------------------------------------------------------------------
def test_design_dictionary_matches_the_code():
    from project.staff_licences import m1_design

    assert m1_design.check()["status"] == "PASS"
    assert {"Staff", "Driver", "Mechanic", "SafetyOfficer", "Dispatcher", "Manager",
            "DrivingLicence"} <= set(m1_design.DESIGN)
