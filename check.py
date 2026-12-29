"""Rebuild the table and optionally reconcile to the published source file."""
from collections import Counter
import csv
from pathlib import Path
import sys

fields = "reviewed brand model iso_named speech_db disclosure scope note document_url secondary_evidence secondary_url".split()


def normalize(path):
    with open(path, encoding="utf-8-sig", newline="") as src:
        reader = csv.reader(src)
        next(reader)
        for selected, date, brand, model, flag, db, group, scope, note, url, report, link in reader:
            if selected != "2026-12-17" or flag not in {"true", "false"}:
                raise ValueError(model)
            yield dict(zip(fields, [date, brand, model, str(int(flag == "true")), db, group, scope, note, url, report, link]))


def check(rows):
    counts = Counter()
    for r in rows:
        if r["reviewed"] != "2026-12-18" or r["iso_named"] not in {"0", "1"}:
            raise ValueError(r["model"])
        if r["speech_db"] and not 0 < float(r["speech_db"]) < 100:
            raise ValueError(r["model"])
        for key in ("document_url", "secondary_url"):
            if (key == "document_url" or r[key]) and not r[key].startswith("https://"):
                raise ValueError(key)
        group = (("Neither", "Number only"), ("Method only", "Both"))[int(r["iso_named"])][bool(r["speech_db"])]
        if group != r["disclosure"]:
            raise ValueError(r["model"])
        counts[group] += 1
    if counts != {"Both": 9, "Method only": 8, "Number only": 2, "Neither": 11}:
        raise ValueError(counts)
    if len({r["document_url"] for r in rows}) != 30 or len({(r["brand"], r["model"]) for r in rows}) != 30:
        raise ValueError("Duplicate record")
    if len({r["brand"] for r in rows}) != 21 or len({r["brand"] for r in rows if r["disclosure"] == "Both"}) != 6:
        raise ValueError("Brand count")
    print("ISO named | Numeric | No number")
    print("Yes       | %7d | %9d" % (counts["Both"], counts["Method only"]))
    print("No        | %7d | %9d" % (counts["Number only"], counts["Neither"]))


if __name__ == "__main__":
    with (Path(__file__).parent / "data/disclosures.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    check(rows)
    if len(sys.argv) > 1:
        if list(normalize(sys.argv[1])) != rows:
            raise ValueError("Source snapshot differs")
        print("All 30 rows match the supplied source.")
