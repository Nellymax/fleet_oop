"""Maintenance and Inspections - MILESTONE 2: Encapsulation and Abstraction

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Implement the core classes of this module in Python 3.x.
  2. Make attributes private/protected (_name or __name) and expose them through properties or methods.
  3. Hide internal details behind a small, clean public interface.
  4. Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

HINTS FOR THIS MODULE
  Private: _cost, _start_date, _end_date, _next_service_date, _result.
  Validate: cost >= 0, end_date not before start_date, result one of
  Pass/Fail/Conditional, remarks length limit.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.maintenance_inspections as m; print(m.run_all())"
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
