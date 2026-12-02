"""Staff and Licences - MILESTONE 5: Testing, Data Integrity and Presentation

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Enforce data integrity everywhere: no negative values, no illegal state changes, no duplicates where the rules forbid them.
  2. Write tests in tests/test_staff_licences.py (pytest) that try to break each rule and confirm it is rejected.
  3. Replace the TODO in check() with real assertions that return PASS or FAIL.
  4. Prepare 2-3 minutes of presentation notes for this module: design, one OOP principle per milestone, one live demo.

HINTS FOR THIS MODULE
  Rules: phone and national_id unique; a Suspended/Retired driver, or one
  without a valid unexpired licence, cannot be assigned a vehicle; licence
  dates consistent; illegal status changes rejected (e.g. Retired ->
  Active).

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""

TITLE = "Testing, Data Integrity and Presentation"
INSTRUCTIONS = "See the module docstring at the top of this file."


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}.

    TODO: replace the body with real checks for this milestone. Keep returning
    "TODO" until your work is finished, then return "PASS" when every
    assertion holds (or "FAIL" with a message explaining what broke).
    """
    return {"status": "TODO", "message": "Milestone 5 not implemented yet."}
