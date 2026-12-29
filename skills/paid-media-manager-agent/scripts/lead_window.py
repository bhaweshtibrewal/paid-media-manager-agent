#!/usr/bin/env python3
"""Compare lead quality across sources on the same days only.

usage: lead_window.py leads.csv [--min-days N]

CSV columns: source, date (YYYY-MM-DD), status. Optional: contact (any stable key, used to count repeats).
Status words: qualified, unqualified, invalid, duplicate (case ignored). Anything else counts as unqualified.
Only dates that every source has are kept, so a long run is never compared with a short one.
Standard library only.
"""
import argparse
import csv
import sys
from collections import defaultdict

KNOWN = {"qualified", "unqualified", "invalid", "duplicate"}


def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for need in ("source", "date", "status"):
        if rows and need not in rows[0]:
            raise SystemExit(f"lead_window: missing column '{need}'")
    return rows


def compare(rows):
    days = defaultdict(set)
    for r in rows:
        days[r["source"].strip()].add(r["date"].strip())
    if not days:
        return [], []
    shared = sorted(set.intersection(*days.values()))
    keep = set(shared)
    stats = defaultdict(lambda: defaultdict(int))
    seen = defaultdict(set)
    for r in rows:
        if r["date"].strip() not in keep:
            continue
        src = r["source"].strip()
        st = r["status"].strip().lower()
        st = st if st in KNOWN else "unqualified"
        contact = (r.get("contact") or "").strip().lower()
        if contact and contact in seen[src]:
            st = "duplicate"
        if contact:
            seen[src].add(contact)
        stats[src]["total"] += 1
        stats[src][st] += 1
    table = []
    for src in sorted(stats):
        s = stats[src]
        t = s["total"]
        table.append({"source": src, "leads": t,
                      "qualified_pct": round(100 * s["qualified"] / t, 1),
                      "invalid_pct": round(100 * s["invalid"] / t, 1),
                      "duplicate_pct": round(100 * s["duplicate"] / t, 1)})
    return shared, table


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "paid-media-manager-agent"
CREW_KEYS = {'min_days': ('--min-days', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--min-days", type=int, default=7)
    a = ap.parse_args(argv)
    shared, table = compare(load(a.csv))
    if not shared:
        print("No date is shared by every source. Nothing to compare.")
        return 2
    print(f"Window: {shared[0]} to {shared[-1]} ({len(shared)} shared days)")
    print("source | leads | qualified % | invalid % | duplicate %")
    for r in table:
        print(f"{r['source']} | {r['leads']} | {r['qualified_pct']} | {r['invalid_pct']} | {r['duplicate_pct']}")
    if len(shared) < a.min_days:
        print(f"Warning: only {len(shared)} shared days. Treat the result as early.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
