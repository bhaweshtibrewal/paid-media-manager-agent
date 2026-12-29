import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/paid-media-manager-agent/scripts/lead_window.py"
spec = importlib.util.spec_from_file_location("lead_window", P)
lw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lw)


def rows(*items):
    return [dict(zip(("source", "date", "status", "contact"), i)) for i in items]


def test_only_shared_days_count():
    r = rows(("a", "2030-01-01", "qualified", "x1"), ("a", "2030-01-02", "invalid", "x2"),
             ("b", "2030-01-02", "qualified", "y1"))
    shared, table = lw.compare(r)
    assert shared == ["2030-01-02"]
    a = [t for t in table if t["source"] == "a"][0]
    assert a["leads"] == 1 and a["invalid_pct"] == 100.0


def test_repeat_contact_is_duplicate():
    r = rows(("a", "2030-01-01", "qualified", "same"), ("a", "2030-01-01", "qualified", "same"),
             ("b", "2030-01-01", "qualified", "z"))
    _, table = lw.compare(r)
    a = [t for t in table if t["source"] == "a"][0]
    assert a["duplicate_pct"] == 50.0 and a["qualified_pct"] == 50.0


def test_unknown_status_is_unqualified():
    _, table = lw.compare(rows(("a", "2030-01-01", "maybe", ""), ("b", "2030-01-01", "qualified", "")))
    a = [t for t in table if t["source"] == "a"][0]
    assert a["qualified_pct"] == 0.0


def test_no_overlap():
    shared, table = lw.compare(rows(("a", "2030-01-01", "qualified", ""), ("b", "2030-01-02", "qualified", "")))
    assert shared == [] and table == []
