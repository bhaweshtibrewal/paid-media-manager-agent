import contextlib
import importlib.util
import io
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/paid-media-manager-agent/scripts/budget_fit.py"
spec = importlib.util.spec_from_file_location("budget_fit", P)
bf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bf)


def run(line):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rc = bf.main(line.split("|"))
        except SystemExit as e:
            rc = e.code
    return rc, out.getvalue() + err.getvalue()


BASE = "--budget|500|--profit|300|--close|20|--cpc|"


def test_sums_on_a_known_case():
    rc, said = run(BASE + "2.10-6.40|--rate|4|--things|36")
    assert rc == 0
    for part in ("Set 16.45 a day", "cost you: 60 ", "238", "78", "3.5%", "10.7%", "ONLY WITH A CAP. It pays below 2.40 a click",
                 "STOP at 180", "THINGS YOU CAN TEST: 2.", "36 things need 6,480"):
        assert part in said, (part, said)


def test_the_four_verdicts():
    assert "DO NOT START. One click" in run("--budget|500|--profit|10|--close|5|--cpc|2")[1]
    assert "DO NOT START. The page" in run(BASE + "2.10-6.40|--rate|1")[1]
    assert "WORTH A TEST" in run(BASE + "1|--rate|5")[1]
    assert "OPEN" in run(BASE + "2.10-6.40")[1]


def test_too_little_money_is_said():
    said = run("--budget|100|--profit|300|--close|20|--cpc|2|--rate|4")[1]
    assert "Your money ends first" in said and "or 2 months" in said and "TEST: 0" in said


def test_numbers_as_people_write_them():
    assert "A month: 1,234" in run("--budget|1,234.50|--profit|$300|--close|20%|--cpc|2.10 to 6.40")[1]


def test_bad_input_stops_with_a_reason():
    for line, word in [(BASE + "abc", "not a number"), (BASE + "0", "above 0"), (BASE + "1-2-3", "range"),
                       (BASE + "2|--rate|0.04", "write 4"), ("--budget|500|--profit|300|--close|120|--cpc|2", "more than 100"),
                       ("--budget|500|--cpc|2", "required"), (BASE, "not a number"), (BASE + "2026-11-09", "range")]:
        rc, said = run(line)
        assert rc == 2 and word in said, (line, said)


def test_stop_counts_against_the_poisson_table():
    # P(X<=0|3)=.050, P(X<=1|5)=.040 and P(X<=2|5)=.125, P(X<=4|8)=.0996, P(X<=7|12)=.0895
    assert [bf.stop_count(k) for k in (2, 3, 5, 8, 12)] == [-1, 0, 1, 4, 7]


# Mistakes found on 2027-01-02.
def test_a_decimal_comma_is_never_read_as_a_hundred_times_more():
    for line in (BASE + "2,10-6,40", BASE + "1,5", BASE + "0,50", "--budget|1,234,50|--profit|300|--close|20|--cpc|2", "--budget|500|--profit|300|--close|2,5|--cpc|2"):
        rc, said = run(line)
        assert rc == 2 and "Write it like 1,234.50" in said, (line, said)
    for text, want in (("1,234", 1234), ("1,234,567.5", 1234567.5), ("1,00,000", 100000), ("12,34,567", 1234567), ("2.10", 2.1)):
        assert bf.num(text) == want, text


def test_money_that_is_exactly_enough_is_enough():
    said = run("--budget|21|--profit|100|--close|7|--cpc|0.1")[1]
    assert "TEST: 1." in said and "ends first" not in said and " 210" in said, said
    assert "TEST: 20." in run("--budget|420|--profit|100|--close|7|--cpc|2")[1]


def test_a_share_below_one_is_shown_as_it_was_read():
    said = run("--budget|500|--profit|300|--close|0.2|--cpc|2|--rate|0.5")[1]
    assert "0.2% of leads buy" in said and "--close 0.2 was read as 0.2 in 100" in said and "--rate 0.5 was read as 0.5 in 100" in said, said
    said = run("--budget|500|--profit|300|--close|2.5|--cpc|2")[1]
    assert "2.5% of leads buy" in said and "was read as" not in said, said
    assert "(a customer leaves 300, 20% of leads buy)" in run(BASE + "2")[1]
