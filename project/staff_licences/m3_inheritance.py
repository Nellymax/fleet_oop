"""Staff and Licences - MILESTONE 3: Inheritance and Code Reusability

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
  2. Put shared attributes and behaviour in the base class; put only what differs in subclasses.
  3. Show the reuse (for example call super().__init__ and reuse base methods).
  4. In docs/staff_licences.md, discuss ONE design risk of inheritance and how you avoided it.

HINTS FOR THIS MODULE
  Base Staff holds the shared attributes. Driver adds employment_status
  (Active/Suspended/Retired) and licences; Mechanic adds specialty;
  SafetyOfficer adds certification_no. Risk to discuss: fragile base class /
  deep hierarchies. Keep it one level deep and use composition for
  DrivingLicence.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.staff_licences as m; print(m.run_all())"
"""

TITLE = "Inheritance and Code Reusability"
INSTRUCTIONS = "See the module docstring at the top of this file."


def check():
    """Return {"status": "PASS" | "FAIL" | "TODO", "message": "..."}.

    TODO: replace the body with real checks for this milestone. Keep returning
    "TODO" until your work is finished, then return "PASS" when every
    assertion holds (or "FAIL" with a message explaining what broke).
    """
    return {"status": "TODO", "message": "Milestone 3 not implemented yet."}
