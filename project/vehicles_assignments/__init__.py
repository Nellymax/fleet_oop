"""Vehicles and Assignments module (independent).

Owner: Member 2 - TODO: put your name here

This package must NEVER import another module from project/. main.py is the
only place where modules meet. Each milestone lives in its own file below,
so a problem in one file cannot stop the others from loading.
"""
import importlib

MODULE_NAME = "vehicles_assignments"
MODULE_TITLE = "Vehicles and Assignments"
OWNER = "Member 2"

MILESTONES = {
    1: ("m1_design", "Object-Oriented Design & UML Modelling"),
    2: ("m2_encapsulation", "Encapsulation and Abstraction"),
    3: ("m3_inheritance", "Inheritance and Code Reusability"),
    4: ("m4_polymorphism", "Polymorphism and Flexible Behavior"),
    5: ("m5_integrity", "Testing, Data Integrity and Presentation"),
}


def milestone_map():
    """Where each milestone lives: {number: (title, file inside this module)}."""
    return {n: (title, f"project/{MODULE_NAME}/{fname}.py") for n, (fname, title) in MILESTONES.items()}


def load_milestone(number):
    """Import one milestone file and return the module object."""
    fname, _ = MILESTONES[number]
    return importlib.import_module(f"{__name__}.{fname}")


def run_milestone(number):
    """Run one milestone check. Never raises: errors become status 'ERROR'."""
    _, title = MILESTONES[number]
    try:
        result = load_milestone(number).check()
        status = result.get("status", "ERROR")
        message = result.get("message", "")
    except Exception as exc:  # one broken milestone must not break the rest
        status, message = "ERROR", f"{type(exc).__name__}: {exc}"
    return {"module": MODULE_NAME, "milestone": number, "title": title,
            "status": status, "message": message}


def run_all():
    """Run all five milestone checks for this module."""
    return [run_milestone(n) for n in MILESTONES]


from .m2_encapsulation import Fleet, Vehicle, VehicleAssignment
from .m3_inheritance import DieselVehicle, PetrolVehicle
