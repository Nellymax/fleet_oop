# Assumptions

The brief allows reasonable, well-stated assumptions. List them here so the
examiner can see them. Replace TODO lines with your decisions.

## Project-wide

1. **Domain:** a Transport, Logistics and Fleet Management information system for a
   passenger-bus company. The business rules come from the team's existing
   Fleet_management_db design (staff, vehicles, assignments, routes, trips,
   maintenance, inspections, incidents, fuel records, audit log).
2. **No database:** this project is pure Python object-oriented code. Data is held in
   memory in objects and plain lists/dicts. There is no SQL connection.
3. **Language:** Python 3.10 or newer, tests with pytest.
4. **Independence:** each module is complete on its own and never imports another
   module. main.py is the only place they come together. Ids (driver_id,
   vehicle_id, trip_id) are passed as plain numbers between modules.
5. **Currency and units:** money in Ugandan shillings (UGX), distances in km, dates as
   `datetime.date`, timestamps as `datetime.datetime`.
6. **Status values** follow the original design:
   - Vehicle: Available, On Trip, Under Maintenance, Retired
   - Trip: Scheduled, In Progress, Completed, Cancelled
   - Inspection result: Pass, Fail, Conditional
   - Incident severity: Minor, Moderate, Severe, Fatal
7. **Validation style:** invalid data raises `ValueError` (or a custom exception the
   module defines) and never silently corrects the value.
8. TODO: any other team-wide assumption.

## Per module

### 1. Staff and Licences
- TODO

### 2. Vehicles and Assignments
- TODO

### 3. Trips and Routes
- TODO (state your short/long route distance threshold here)

### 4. Maintenance and Inspections
- TODO

### 5. Incidents, Fuel and Audit
- TODO
