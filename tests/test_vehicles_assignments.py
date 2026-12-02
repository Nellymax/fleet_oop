"""Tests for the Vehicles and Assignments module (owner: Member 2).

These start as structure checks so the scaffold is green on day one. As you
implement each milestone, ADD tests below that try to break your rules.
"""
import importlib
import pathlib

import pytest

PKG = "project.vehicles_assignments"
SIBLINGS = ["staff_licences", "vehicles_assignments", "trips_routes",
            "maintenance_inspections", "incidents_fuel_audit"]


@pytest.fixture(scope="module")
def mod():
    return importlib.import_module(PKG)


def test_module_metadata(mod):
    assert mod.MODULE_NAME == "vehicles_assignments"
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
def test_milestone_check_does_not_fail(mod, number):
    result = mod.run_milestone(number)
    assert result["status"] in {"PASS", "TODO"}, result["message"]


def test_run_all_returns_five_results(mod):
    results = mod.run_all()
    assert [r["milestone"] for r in results] == [1, 2, 3, 4, 5]


def test_module_is_independent():
    """No file in this module may import a sibling module."""
    folder = pathlib.Path("project") / "vehicles_assignments"
    others = [s for s in SIBLINGS if s != "vehicles_assignments"]
    for py in folder.glob("*.py"):
        text = py.read_text(encoding="utf-8")
        for other in others:
            assert f"project.{other}" not in text, f"{py} imports {other}"
            assert f"from {other}" not in text, f"{py} imports {other}"


# TODO (Milestone 5): add tests that try to break this module's integrity rules.

from datetime import date


def test_vehicle_validation_rejects_bad_values():
    from project.vehicles_assignments import Vehicle

    with pytest.raises(ValueError):
        Vehicle(1, "", "Toyota", "Coaster", 2020, 30)
    with pytest.raises(ValueError):
        Vehicle(1, "UAA 1A", "Toyota", "Coaster", 1989, 30)
    with pytest.raises(ValueError):
        Vehicle(1, "UAA 1A", "Toyota", "Coaster", 2020, 0)


def test_assignment_validation_rejects_reversed_dates():
    from project.vehicles_assignments import VehicleAssignment

    with pytest.raises(ValueError):
        VehicleAssignment(1, 10, date(2026, 2, 1), date(2026, 1, 1))


def test_duplicate_plate_and_vehicle_id_are_rejected():
    from project.vehicles_assignments import DieselVehicle, Fleet

    fleet = Fleet()
    fleet.add_vehicle(DieselVehicle(1, "UAA 100A", "Isuzu", "Coach", 2020, 45))
    with pytest.raises(ValueError):
        fleet.add_vehicle(DieselVehicle(2, "uaa 100a", "Toyota", "Coaster", 2021, 30))
    with pytest.raises(ValueError):
        fleet.add_vehicle(DieselVehicle(1, "UAA 101A", "Toyota", "Hiace", 2021, 14))


def test_overlapping_assignment_is_rejected():
    from project.vehicles_assignments import DieselVehicle, Fleet

    fleet = Fleet()
    fleet.add_vehicle(DieselVehicle(1, "UAA 200A", "Isuzu", "Coach", 2020, 45))
    fleet.assign(1, 10, date(2026, 1, 1), date(2026, 1, 10))
    with pytest.raises(ValueError):
        fleet.assign(1, 11, date(2026, 1, 5), date(2026, 1, 8))


def test_maintenance_and_retired_vehicles_cannot_be_assigned():
    from project.vehicles_assignments import DieselVehicle, Fleet

    fleet = Fleet()
    vehicle = DieselVehicle(1, "UAA 300A", "Isuzu", "Coach", 2020, 45)
    fleet.add_vehicle(vehicle)
    vehicle.change_status("Under Maintenance")
    with pytest.raises(ValueError):
        fleet.assign(1, 10, date(2026, 1, 1))
    vehicle.change_status("Retired")
    with pytest.raises(ValueError):
        fleet.assign(1, 10, date(2026, 1, 1))


def test_vehicle_status_transitions_and_fuel_estimates():
    from project.vehicles_assignments import DieselVehicle, PetrolVehicle

    diesel = DieselVehicle(1, "UAA 400A", "Isuzu", "Coach", 2020, 45)
    petrol = PetrolVehicle(2, "UAA 401A", "Toyota", "Hiace", 2021, 14)
    assert diesel.fuel_cost_estimate(10) != petrol.fuel_cost_estimate(10)
    diesel.change_status("On Trip")
    diesel.change_status("Available")
    diesel.change_status("Retired")
    with pytest.raises(ValueError):
        diesel.change_status("Available")