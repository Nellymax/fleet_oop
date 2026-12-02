"""Trips and Routes - MILESTONE 3: Inheritance and Code Reusability

WHAT TO DO (generic instructions - replace this text with your own notes when done)
  1. Build at least one natural inheritance hierarchy: a base class plus specialised subclasses.
  2. Put shared attributes and behaviour in the base class; put only what differs in subclasses.
  3. Show the reuse (for example call super().__init__ and reuse base methods).
  4. In docs/trips_routes.md, discuss ONE design risk of inheritance and how you avoided it.

HINTS FOR THIS MODULE
  Route holds name, origin, destination, distance; ShortRoute and LongRoute
  specialise timing and fare rules (pick your own distance threshold and
  state it in docs/assumptions.md). Risk to discuss: subclasses that
  override too much; keep shared rules in the base.

HOW THIS FILE IS USED
- main.py calls check() and shows the status it returns: "PASS", "FAIL" or "TODO".
- Keep this file self-contained: do NOT import other modules from project/.
- Run only this module:  python -c "import project.trips_routes as m; print(m.run_all())"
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
