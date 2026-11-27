#!/usr/bin/env python3
"""Self-test (synthetic data only): python3 tools/energy/test_energy.py"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import estimate as e

fails = 0
def check(name, got, want):
    global fails
    ok = (abs(got - want) < 1e-6) if isinstance(want, float) else got == want
    fails += not ok
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  got {got!r} want {want!r}"))

CSV = """# synthetic table for the test
key,kind,aliases,rate,hours_per_day,duty,notes,source
led_bulb,elec,led|lampara led,9,5,1,,test
fridge,elec,heladera|fridge,150,24,0.4,,test
heater,elec,estufa electrica|estufa,2000,3,1,,test
water_heater_instant,gas,calefon|calefón,2.0,0.25,1,,test
water_heater_pilot,gas,piloto calefon|piloto,0.01,24,1,,test
stove_burner,gas,hornalla|cocina,0.2,1,1,,test
"""
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "t.csv"; p.write_text(CSV)
    el = e.load_table(p, "elec"); gas = e.load_table(p, "gas")
check("tables split by kind", (len(el), len(gas)), (3, 3))

i = e.parse_line("6 led 9w 5h", el)
check("count", i["count"], 6)
check("led kWh/month = 6*9*5*30/1000", i["amount"], 8.1)
i = e.parse_line("heladera", el)
check("fridge typical: 150*24*0.4*30/1000", i["amount"], 43.2)
check("fridge assumed fields", i["assumed"], ["rating", "hours"])
i = e.parse_line("heladera 365kwh/year", el)
check("label kWh/year -> month", i["amount"], 30.0)
i = e.parse_line("2x estufa 1,5kw 2h", el)
check("kw with comma, 2 units", i["amount"], 2 * 1500 * 2 * 30 / 1000)
check("unknown without rating -> error", "error" in e.parse_line("aspiradora", el), True)
i = e.parse_line("bomba 750w 2h", el)
check("unknown with rating is accepted", round(i["amount"], 3), 45.0)
check("comment ignored", e.parse_line("# x", el), None)

i = e.parse_line("calefon 15min", gas, "gas")
check("calefon 15 min/day: 2.0*0.25*30", i["amount"], 15.0)
i = e.parse_line("piloto calefon", gas, "gas")
check("pilot matched (longest alias wins)", i["key"], "water_heater_pilot")
check("pilot all day: 0.01*24*30", round(i["amount"], 6), 7.2)
i = e.parse_line("estufa 3000kcal 4h", gas, "gas")
check("kcal/h -> m3/h", round(i["amount"], 3), round(3000 / e.KCAL_PER_M3 * 4 * 30, 3))

items = [e.parse_line(l, gas, "gas") for l in ("calefon 15min", "piloto calefon", "cocina 1h")]
r = e.compare(items, bill=60, days=30, kind="gas")
check("gas estimate 15+7.2+6", r["estimate_month"], 28.2)
check("gas high -> alert", r["level"], "high")
check("gas alert mentions smell first", "gas smell" in r["verdict"], True)
r = e.compare(items, bill=60, days=30, kind="gas", estimated_bill=True)
check("estimated bill note", "estimate, not a reading" in r["verdict"], True)
r = e.compare(items, bill=30, days=30, kind="gas")
check("gas ok", r["level"], "ok")
items = [e.parse_line(l, el) for l in ("6 led 9w 5h", "heladera")]
r = e.compare(items, bill=20, days=30)
check("elec low", r["level"], "low")
r = e.compare(items, bill=100, days=31)
check("elec bill normalised to 30 days", r["bill_month"], round(100 / 31 * 30, 1))
check("elec high", r["level"], "high")

check("real table loads", len(e.load_table()) > 10, True)

import meter_log as ml
LOG = """time,reading,tag
2026-01-01 23:00,100.000,start
2026-01-02 07:00,100.160,pilot only
2026-01-02 07:30,100.160,all off
2026-01-02 07:45,100.440,shower
28/01/2026 23:00,99.000,typo
"""
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "log.csv"; p.write_text(LOG)
    rows = ml.load(p)
ivs = ml.intervals(rows)
check("intervals", len(ivs), 4)
check("pilot rate 0.16/8h", round(ivs[0]["per_hour"], 4), 0.02)
check("all off used 0", ivs[1]["used"], 0.0)
check("shower used", round(ivs[2]["used"], 3), 0.28)
check("dd/mm/yyyy parsed and a drop flagged", ivs[3]["error"], "reading went down")
s = ml.summary(ivs)
check("summary excludes the bad interval", round(s["hours"], 2), 8.75)
check("pilot tag rate", round(s["by_tag"]["pilot only"]["per_hour"], 4), 0.02)
print("all ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
