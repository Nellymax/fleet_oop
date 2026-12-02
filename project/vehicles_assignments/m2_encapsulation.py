"""Vehicles and Assignments - MILESTONE 2: Encapsulation and Abstraction

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Implement the core classes of this module in Python 3.x.
  2. Make attributes private/protected (_name or __name) and expose them through properties or methods.
  3. Hide internal details behind a small, clean public interface.
  4. Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

HINTS FOR THIS MODULE
  Private: _plate_number, _seat_capacity, _manufacture_year, _status.
  Validate: plate not empty, seat_capacity > 0, manufacture_year >= 1990,
  assignment end_date not before start_date. Status changes only through
  methods.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.vehicles_assignments as m; print(m.run_all())"
"""

TITLE = "Encapsulation and Abstraction"
INSTRUCTIONS = "See the module docstring at the top of this file."


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}.

    TODO: replace the body with real checks for this milestone. Keep returning
    "TODO" until your work is finished, then return "PASS" when every
    assertion holds (or "FAIL" with a message explaining what broke).
    """
    return {"status": "TODO", "message": "Milestone 2 not implemented yet."}
