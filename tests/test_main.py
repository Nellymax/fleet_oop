"""Integration tests for main.py: modules work together but fail separately."""
import main


def test_main_runs_all_modules_without_failures(capsys):
    code = main.main([])
    out = capsys.readouterr().out
    assert code == 0
    for name in main.MODULES:
        assert name in out


def test_single_module_option(capsys):
    assert main.main(["--module", "trips_routes"]) == 0
    out = capsys.readouterr().out
    assert "trips_routes" in out
    assert "staff_licences" not in out


def test_broken_module_does_not_stop_the_others(monkeypatch):
    monkeypatch.setattr(main, "MODULES", ["does_not_exist", "staff_licences"])
    results = main.run(main.MODULES)
    broken = [r for r in results if r["module"] == "does_not_exist"]
    healthy = [r for r in results if r["module"] == "staff_licences"]
    assert all(r["status"] == "IMPORT-ERROR" for r in broken)
    assert len(healthy) == 5
    assert all(r["status"] in {"PASS", "TODO"} for r in healthy)
