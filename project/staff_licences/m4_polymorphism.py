"""Staff and Licences - MILESTONE 4: Polymorphism and Flexible Behavior

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Give the base class (or an abstract interface) one method that every subclass overrides differently.
  2. Write a short demo that loops over a mixed list of subclass objects and calls that one method.
  3. Show how a NEW subclass could be added without changing the calling code.
  4. Put the demo in the demo() function below so it can be run during the presentation.

HINTS FOR THIS MODULE
  A role_summary() (or introduce()) method on Staff, overridden per role,
  called over a mixed list of staff. A can_be_assigned_vehicle() method that
  is True only for a Driver with a valid, unexpired licence.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""

TITLE = "Polymorphism and Flexible Behavior"
INSTRUCTIONS = "See the module docstring at the top of this file."


def demo():
    """TODO: build the mixed list of objects and show one call behaving differently.
    This is what you run live during the presentation."""
    print("Milestone 4 demo not written yet.")


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}.

    TODO: replace the body with real checks for this milestone. Keep returning
    "TODO" until your work is finished, then return "PASS" when every
    assertion holds (or "FAIL" with a message explaining what broke).
    """
    return {"status": "TODO", "message": "Milestone 4 not implemented yet."}
