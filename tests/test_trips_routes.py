"""Tests for the Trips and Routes module (owner: Member 3).

These start as structure checks so the scaffold is green on day one. As you
implement each milestone, ADD tests below that try to break your rules.
"""
import importlib
import pathlib

import pytest

PKG = "project.trips_routes"
SIBLINGS = ["staff_licences", "vehicles_assignments", "trips_routes",
            "maintenance_inspections", "incidents_fuel_audit"]


@pytest.fixture(scope="module")
def mod():
    return importlib.import_module(PKG)


def test_module_metadata(mod):
    assert mod.MODULE_NAME == "trips_routes"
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
    folder = pathlib.Path("project") / "trips_routes"
    others = [s for s in SIBLINGS if s != "trips_routes"]
    for py in folder.glob("*.py"):
        text = py.read_text(encoding="utf-8")
        for other in others:
            assert f"project.{other}" not in text, f"{py} imports {other}"
            assert f"from {other}" not in text, f"{py} imports {other}"


@pytest.fixture
def route():
    routes = importlib.import_module(f"{PKG}.m3_inheritance")
    return routes.ShortRoute("R001", "Town Route", "Town A", "Town B", 25, 30)


def test_trip_rejects_passenger_count_outside_route_capacity(route):
    trips = importlib.import_module(f"{PKG}.m2_encapsulation")
    with pytest.raises(ValueError, match="positive whole number"):
        trips.Trip("T001", "A001", route, 0)
    with pytest.raises(ValueError, match="exceeds route capacity"):
        trips.Trip("T002", "A002", route, 31)


def test_trip_enforces_legal_state_transitions(route):
    trips = importlib.import_module(f"{PKG}.m2_encapsulation")
    trip = trips.Trip("T001", "A001", route, 20)

    with pytest.raises(ValueError, match="Start the trip"):
        trip.complete_trip()

    trip.start_trip()
    assert trip.status == "In Progress"
    trip.complete_trip()
    assert trip.status == "Completed"

    with pytest.raises(ValueError, match="cannot be cancelled"):
        trip.cancel_trip()


def test_route_is_abstract_and_route_subtypes_calculate_estimates():
    trips = importlib.import_module(f"{PKG}.m2_encapsulation")
    routes = importlib.import_module(f"{PKG}.m3_inheritance")

    with pytest.raises(TypeError):
        trips.Route("R001", "Base", "A", "B", 25, 30)

    short_route = routes.ShortRoute("R002", "Short", "A", "B", 25, 30)
    long_route = routes.LongRoute("R003", "Long", "A", "C", 230, 50)
    assert short_route.calculate_fare() == 17500
    assert long_route.calculate_fare() == 171000
    assert short_route.estimate_duration() == 0.625
    assert long_route.estimate_duration() == pytest.approx(230 / 70)
