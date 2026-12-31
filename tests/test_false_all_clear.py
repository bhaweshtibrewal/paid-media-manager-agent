"""Hard lead lists that once gave a wrong comparison without a word."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/paid-media-manager-agent/scripts/lead_window.py"
spec = importlib.util.spec_from_file_location("lead_window", P)
lw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lw)

HEAD = "source,date,status,contact\n"
WEEK = HEAD + "".join(f"{s},2030-01-{d:02d},{'qualified' if d % 2 else 'unqualified'},{s}{d}{k}\n" for s in ("a", "b") for d in range(1, 11) for k in "xy")


def run(body, *flags):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "l.csv")
        if body is not None:
            p.write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = lw.main([str(p), "--profile", str(pathlib.Path(d, "none.md")), *flags])
            except SystemExit as e:
                code = e.code
        return code, out.getvalue()


def test_blank_last_line_is_ignored():
    code, text = run(WEEK + ",,,\n\n")
    assert code == 0 and "a | 20 | 50.0" in text and "Warning" not in text, text


def test_a_source_in_two_spellings_is_one():
    code, text = run(WEEK.replace("a,2030-01-03", "A ,2030-01-03"))
    assert code == 0 and "a | 20 |" in text and "A |" not in text, text


def test_a_contact_counts_once_with_its_best_status():
    body = HEAD + "a,2030-01-01,unqualified,p1\na,2030-01-01,Qualified,P1\nb,2030-01-01,qualified,p2\nb,2030-01-01,invalid,p2\n"
    _, text = run(body)
    assert "a | 2 | 50.0 | 0.0 | 50.0" in text and "b | 2 | 50.0 | 0.0 | 50.0" in text, text


def test_unknown_and_empty_status_words_are_named():
    code, text = run(WEEK.replace("2030-01-01,qualified", "2030-01-01,yes", 1).replace("2030-01-02,unqualified", "2030-01-02,", 1))
    assert code == 1 and "yes (1)" in text and "(empty) (1)" in text, text
    code, text = run(WEEK + "a,2030-01-05\n")
    assert code == 1 and "(empty) (1)" in text, text


def test_rows_without_a_source_or_a_date_are_named():
    code, text = run(WEEK + ",2030-01-04,qualified,z\na,,qualified,z\n")
    assert code == 1 and "2 row(s) without a source or a date" in text and "line 42, 43" in text, text


def test_file_saved_by_excel():
    body = WEEK.replace("source,date", "Source,Date", 1)
    for raw in (body.encode("utf-8-sig"), body.encode("utf-16"), body.replace(",", ";").encode()):
        assert run(raw)[0] == 0, run(raw)[1]


def test_nothing_compared_is_exit_2():
    for body in (None, "", HEAD, HEAD + ",,,\n", "source,date\na,2030-01-01\n", HEAD + "a,31/12/2025,qualified,x\nb,02/01/2026,qualified,y\n",
                 HEAD + "a,2030-01-01,qualified,x\n"):
        code, text = run(body)
        assert code == 2 and text.strip(), (body, code, text)
    assert run(WEEK, "--from", "01/02/2030")[0] == 2
