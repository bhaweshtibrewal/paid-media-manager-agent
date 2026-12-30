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


def test_few_leads_keep_the_shared_range_not_only_shared_days():
    r = rows(("a", "2030-01-01", "qualified", "1"), ("a", "2030-01-04", "qualified", "2"), ("a", "2030-01-08", "invalid", "3"),
             ("b", "2030-01-02", "qualified", "4"), ("b", "2030-01-04", "invalid", "5"), ("b", "2030-01-09", "qualified", "6"))
    shared, table = lw.compare(r)
    assert (shared[0], shared[-1], len(shared)) == ("2030-01-02", "2030-01-08", 7)
    assert {t["source"]: t["leads"] for t in table} == {"a": 2, "b": 2}


def _main(text, *flags):
    import contextlib, io, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "l.csv")
        p.write_text(text, encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            try:
                return lw.main([str(p), "--profile", str(pathlib.Path(tmp, "none.md")), *flags]), out.getvalue()
            except SystemExit as e:
                return e.code, out.getvalue()


def test_bad_files_never_pass():
    head = "source,date,status\n"
    assert "missing column" in str(_main("")[0])
    assert "missing column 'status'" in str(_main("source,date\na,2030-01-01\n")[0])
    assert "not a date" in str(_main(head + "a,01/02/2030,qualified\n")[0])
    assert _main(head)[0] == 2
    assert _main(head + "a,2030-01-01,qualified\n")[0] == 2
    rc, said = _main(head + '"a, east",2030-01-01,qualified\nb,2030-01-08,invalid\nb,2030-01-01,qualified\n"a, east",2030-01-08,qualified\n')
    assert rc == 1 and "a, east | 2 | 100.0" in said and "under 10 leads" in said


def test_from_and_to_show_a_silent_source():
    text = "source,date,status\na,2030-01-02,qualified\nb,2030-01-20,qualified\n"
    rc, said = _main(text, "--from", "2030-01-01", "--to", "2030-01-10")
    assert rc == 1 and "b | 0 |" in said
