"""Staff and Licences - MILESTONE 2: Encapsulation and Abstraction

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Implement the core classes of this module in Python 3.x.
  2. Make attributes private/protected (_name or __name) and expose them through properties or methods.
  3. Hide internal details behind a small, clean public interface.
  4. Add validation that rejects invalid data (empty names, negative amounts, illegal states) by raising ValueError.

HINTS FOR THIS MODULE
  Private: _phone, _national_id, _hire_date, _employment_status. Validate:
  names not empty, phone and national_id not empty, licence expiry_date
  later than issue_date, licence_class not empty.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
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
