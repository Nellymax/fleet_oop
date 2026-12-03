"""Fleet Management System - application entry point.

Loads all five project packages and executes every milestone (M1-M5).
Each milestone is imported separately through its package registry so an
error in one milestone does not prevent the remaining files from running.

Run from the project root:
    python main.py
    python main.py -v
    python main.py --module staff_licences -v
"""
import argparse
import importlib
import sys

# These names must match the folders inside project/.
MODULES = [
    "staff_licences",
    "vehicles_assignments",
    "trips_routes",
    "maintenance_inspections",
    "incidents_fuel_audit",
]

BAD = {"FAIL", "ERROR", "IMPORT-ERROR"}
MILESTONES = range(1, 6)


def load_module(name):
    """Import one project package; return (module, error)."""
    try:
        return importlib.import_module(f"project.{name}"), None
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


def run(module_names):
    """Import and run every milestone file in the selected packages."""
    results = []

    for name in module_names:
        package, error = load_module(name)

        if package is None:
            for number in MILESTONES:
                results.append({
                    "module": name,
                    "milestone": number,
                    "title": "-",
                    "status": "IMPORT-ERROR",
                    "message": error,
                })
            continue

        # Import and execute M1, M2, M3, M4 and M5 independently.
        for number in MILESTONES:
            try:
                result = package.run_milestone(number)
                # Use the folder name, even if a package's metadata is incorrect.
                result["module"] = name
                results.append(result)
            except Exception as exc:
                results.append({
                    "module": name,
                    "milestone": number,
                    "title": "-",
                    "status": "ERROR",
                    "message": f"{type(exc).__name__}: {exc}",
                })

    return results


def print_report(results, verbose=False):
    """Display a summary table and, optionally, each milestone message."""
    print(f"{'MODULE':<26}" + "".join(f"{'M' + str(i):<14}" for i in MILESTONES))
    print("-" * 96)

    for name in dict.fromkeys(result["module"] for result in results):
        row = {
            result["milestone"]: result["status"]
            for result in results if result["module"] == name
        }
        print(f"{name:<26}" + "".join(
            f"{row.get(number, '-'):<14}" for number in MILESTONES
        ))

    if verbose:
        print()
        for result in results:
            print(
                f"[{result['status']}] {result['module']} "
                f"M{result['milestone']}: {result['message']}"
            )

    total = len(results)
    passed = sum(result["status"] == "PASS" for result in results)
    print(f"\n{passed}/{total} milestone checks passing.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Import and run all Fleet Management System modules."
    )
    parser.add_argument(
        "--module", choices=MODULES, help="run only one project module"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="print the message from every milestone"
    )
    args = parser.parse_args(argv)

    selected_modules = [args.module] if args.module else MODULES
    results = run(selected_modules)
    print_report(results, args.verbose)
    return 1 if any(result["status"] in BAD for result in results) else 0


if __name__ == "__main__":
    sys.exit(main())
