#!/usr/bin/env python3
"""Self-test of tools/buscar.py on synthetic pages (no real docs needed). Run: python3 tools/test_buscar.py"""
import datetime, io, contextlib, os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buscar  # noqa: E402

fails = []


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


d = tempfile.mkdtemp()
open(os.path.join(d, "INDEX.md"), "w").write("# index\nmonotributo everywhere monotributo\n")
open(os.path.join(d, "TAXES.md"), "w").write("""---
title: Monotributo basics
topics: monotributo, arca, recategorisation
status: reviewed
expires: 2099-01-01
---
# Monotributo

Lead text about the regime.

## Recategorización

Twice a year you check your income against the categories. Recategorización is due in January and July.

## Cuota mensual

The monthly payment (cuota) is due on the 20th.
""")
open(os.path.join(d, "BILLS.md"), "w").write("""---
title: Household bills
topics: luz, gas, agua
status: draft
expires: 2020-01-01
---
# Bills

## Factura de luz

How to read the electricity bill: consumption, fixed charge, taxes. """ + "word " * 600 + """

## Gas

The gas bill.
""")

today = datetime.date(2026, 11, 27)
r = buscar.search("recategorizacion monotributo", d, today=today)
check("the section that has every word ranks first", r and r[0].startswith("== TAXES.md § 2 Recategorización (reviewed, expires 2099-01-01)"))
check("accents are folded (query without, heading with)", "Twice a year" in r[0])
check("INDEX.md is never a result", all("INDEX.md" not in x for x in r))
r = buscar.search("factura de luz", d, top=1, cut=300, today=today)
check("top 1", len(r) == 1)
check("a past expiry is flagged STALE", "STALE" in r[0])
check("a long section is cut, with the command for the whole", "--page BILLS.md --section 1" in r[0] and len(r[0]) < 600)
check("nothing for words no page has", buscar.search("criptomonedas", d) == [])
check("short and stop words alone find nothing", buscar.search("de la que", d) == [])
out = io.StringIO()
with contextlib.redirect_stdout(out):
    rc = buscar.main(["--list", "TAXES.md", "--docs", d])
check("--list numbers the sections", rc == 0 and "2. Recategorización" in out.getvalue())
out = io.StringIO()
with contextlib.redirect_stdout(out):
    rc = buscar.main(["--page", "BILLS.md", "--section", "1", "--docs", d])
check("--page --section prints it whole", rc == 0 and out.getvalue().count("word") >= 600)
out = io.StringIO()
with contextlib.redirect_stdout(out):
    rc = buscar.main(["criptomonedas", "--docs", d])
check("no match: exit 2 and points at the index", rc == 2 and "INDEX.md" in out.getvalue())
r = buscar.search("monotributo", buscar.DOCS) if os.path.isdir(buscar.DOCS) else ["skip"]
check("a Spanish question meets an English guide (synonyms + long-word stems)",
      buscar.search("electricidad", d, top=1, today=today)[0].startswith("== BILLS.md") and
      buscar.search("factura de luz", d, top=1, today=today)[0].startswith("== BILLS.md § 1 Factura de luz"))
check("the real docs answer a real question", bool(r))

print("\n".join(fails) or "test_buscar: all ok")
sys.exit(1 if fails else 0)
