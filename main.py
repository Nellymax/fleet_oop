"""Fleet Management System (OOP project) - entry point.

Imports every module and runs the five milestone checks of each one.
A module that fails to import, or a milestone that raises, is reported and
skipped: it never stops the other modules.

Usage:
    python main.py                      run everything
    python main.py --module trips_routes
    python main.py -v                   also print each milestone's message
Exit code: 0 when nothing FAILED/ERRORED (TODO is allowed), 1 otherwise.
"""
import argparse
import importlib
import sys

MODULES = [
    "staff_licences",
    "vehicles_assignments",
    "trips_routes",
    "maintenance_inspections",
    "incidents_fuel_audit",
]

BAD = {"FAIL", "ERROR", "IMPORT-ERROR"}


def load_module(name):
    """Return (module, None) or (None, error_text). Never raises."""
    try:
        return importlib.import_module(f"project.{name}"), None
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


def run(module_names):
    """Run the chosen modules and return a list of result dicts."""
    results = []
    for name in module_names:
        module, error = load_module(name)
        if module is None:
            for n in range(1, 6):
                results.append({"module": name, "milestone": n, "title": "-",
                                "status": "IMPORT-ERROR", "message": error})
            continue
        try:
            results.extend(module.run_all())
        except Exception as exc:
            for n in range(1, 6):
                results.append({"module": name, "milestone": n, "title": "-",
                                "status": "ERROR", "message": f"{type(exc).__name__}: {exc}"})
    return results


def print_report(results, verbose=False):
    names = []
    for r in results:
        if r["module"] not in names:
            names.append(r["module"])
    print(f"{'MODULE':<26}" + "".join(f"{'M' + str(i):<14}" for i in range(1, 6)))
    print("-" * 96)
    for name in names:
        row = {r["milestone"]: r["status"] for r in results if r["module"] == name}
        print(f"{name:<26}" + "".join(f"{row.get(i, '-'):<14}" for i in range(1, 6)))
    if verbose:
        print()
        for r in results:
            print(f"[{r['status']}] {r['module']} M{r['milestone']}: {r['message']}")
    total = len(results)
    passed = sum(r["status"] == "PASS" for r in results)
    print(f"\n{passed}/{total} milestone checks passing.")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run all module milestone checks.")
    parser.add_argument("--module", choices=MODULES, help="run a single module")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)
    results = run([args.module] if args.module else MODULES)
    print_report(results, args.verbose)
    return 1 if any(r["status"] in BAD for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
