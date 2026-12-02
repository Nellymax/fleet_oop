"""Tests for the Maintenance and Inspections module (owner: Member 4).

These start as structure checks so the scaffold is green on day one. As you
implement each milestone, ADD tests below that try to break your rules.
"""
import importlib
import pathlib

import pytest

PKG = "project.maintenance_inspections"
SIBLINGS = ["staff_licences", "vehicles_assignments", "trips_routes",
            "maintenance_inspections", "incidents_fuel_audit"]


@pytest.fixture(scope="module")
def mod():
    return importlib.import_module(PKG)


def test_module_metadata(mod):
    assert mod.MODULE_NAME == "maintenance_inspections"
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
    folder = pathlib.Path("project") / "maintenance_inspections"
    others = [s for s in SIBLINGS if s != "maintenance_inspections"]
    for py in folder.glob("*.py"):
        text = py.read_text(encoding="utf-8")
        for other in others:
            assert f"project.{other}" not in text, f"{py} imports {other}"
            assert f"from {other}" not in text, f"{py} imports {other}"


# TODO (Milestone 5): add tests that try to break this module's integrity rules.
