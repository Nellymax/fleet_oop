"""Polymorphism and Flexible Behavior - Vehicles and Assignments."""
from .m2_encapsulation import Fleet
from .m3_inheritance import DieselVehicle, PetrolVehicle

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "See the module docstring at the top of this file."


def demo():
    fleet = Fleet()
    fleet.add_vehicle(DieselVehicle(1, "UAA 101A", "Isuzu", "Coach", 2020, 45))
    fleet.add_vehicle(PetrolVehicle(2, "UAA 102A", "Toyota", "Hiace", 2022, 14))
    for vehicle in fleet.vehicles:
        print(f"{vehicle.describe()}: {vehicle.fuel_cost_estimate(100):,.0f} UGX for 100 km")
    print(f"Fleet total: {fleet.total_fuel_cost_estimate(100):,.0f} UGX")


def check():
    fleet = Fleet()
    fleet.add_vehicle(DieselVehicle(1, "UAA 101A", "Isuzu", "Coach", 2020, 45))
    fleet.add_vehicle(PetrolVehicle(2, "UAA 102A", "Toyota", "Hiace", 2022, 14))
    estimates = [vehicle.fuel_cost_estimate(10) for vehicle in fleet.vehicles]
    if len(estimates) != 2 or estimates[0] == estimates[1]:
        return {"status": "FAIL", "message": "polymorphic estimates are not different"}
    if fleet.total_fuel_cost_estimate(10) != sum(estimates):
        return {"status": "FAIL", "message": "Fleet did not aggregate fuel estimates"}
    return {"status": "PASS", "message": "Mixed vehicle fleet uses polymorphism."}