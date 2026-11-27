#!/usr/bin/env python3
"""Estimate a home's monthly electricity (kWh) or natural-gas (m3) use from the
appliances a person names, and compare it with the bill to flag abnormal use:
waste, a faulty appliance, an electrical leak or a GAS LEAK.

Stdlib only, offline. Typical values live in appliances.csv next to this file
(each row carries its source); anything the person states (watts, kcal/h, hours,
minutes, a label's kWh/year) overrides the typical value.

Input: one appliance per line (file or stdin), free text, Spanish or English
(the aliases in appliances.csv are runtime matching strings, not prose):
    6 led 9w 5h            heladera            heladera 420kwh/year
    estufa 2000w 3h        pc 150w 24h
  gas (with --gas):
    calefon 15min          piloto calefon      cocina 1h      horno 30min
    estufa 3000kcal 4h
Usage:
    python3 tools/energy/estimate.py items.txt --bill 320 --days 30 --price 150
    python3 tools/energy/estimate.py --gas items.txt --bill 60 --days 30 --estimated-bill
    python3 tools/energy/estimate.py --list [--gas]
The person's own list is private: keep it under private/, never in git.
"""
import argparse, csv, re, sys
from pathlib import Path

DATA = Path(__file__).with_name("appliances.csv")
DAYS_MONTH = 30
KCAL_PER_M3 = 9300  # natural gas, nominal; see the source row "gas_kcal_per_m3" note in appliances.csv
UNIT = {"elec": "kWh", "gas": "m3"}

GAS_HIGH = ("ABNORMAL: the bill is well above what this list explains. Safety first: if there is any gas smell, "
            "do not touch switches or flames, open windows, leave and call the gas company's emergency line. "
            "With no smell: turn off every gas appliance AND its pilot light and watch the meter's smallest dial "
            "for 15-30 minutes; if it moves, there is a leak: call a licensed gas fitter. "
            "Also check whether the bill was an estimate (marked LE): estimates use past periods, possibly "
            "another occupant's, and the next real reading corrects them.")
ELEC_HIGH = ("ABNORMAL: the bill is well above what this list explains: something is missing from the list, used "
             "longer than said, faulty (worn fridge door seals, ice build-up, a water heater's thermostat), or a hidden "
             "load or someone else's connection. (A leak to earth cannot explain a big gap if the differential switch "
             "works: at 30 mA it trips above about 7 W; test it monthly with its T button.) "
             "Meter test: unplug or switch off every appliance (main switch still on) and watch the meter: it must stop. "
             "If it still counts, something hidden is drawing power or leaking: call a licensed electrician. "
             "If it counts even with the home's main switch off, ask the distributor to check the meter.")
LOW = "below the list: hours or ratings in the list are probably overstated, or the bill is an estimate."
OK = "the list explains the bill (within 30%)."


def load_table(path=DATA, kind=None):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(l for l in f if not l.startswith("#")):
            r["rate"] = float(r["rate"])
            r["hours_per_day"] = float(r["hours_per_day"])
            r["duty"] = float(r["duty"])
            r["aliases"] = [a.strip().lower() for a in r["aliases"].split("|") if a.strip()]
            if kind is None or r["kind"] == kind:
                rows.append(r)
    return rows


def _num(s):
    return float(s.replace(",", "."))


def _take(pattern, text):
    m = re.search(pattern, text)
    if not m:
        return None, text
    return m, text[:m.start()] + " " + text[m.end():]


def parse_line(line, table, kind="elec"):
    """One appliance line -> dict with the monthly amount (kWh or m3), or None for blanks."""
    text = line.strip().lower()
    if not text or text.startswith("#"):
        return None
    count = 1
    m = re.match(r"^(\d+)\s*(?:x\s+|x(?=\d)|\s+)", text)
    if m:
        count = int(m.group(1))
        text = text[m.end():]
    per_year = None
    m, text = _take(r"(\d+(?:[.,]\d+)?)\s*(?:kwh|m3)\s*/\s*(?:year|a[nñ]o|yr)", text)
    if m:
        per_year = _num(m.group(1))
    rate = None
    if kind == "elec":
        m, text = _take(r"(\d+(?:[.,]\d+)?)\s*(kw|w)\b", text)
        if m:
            rate = _num(m.group(1)) * (1000 if m.group(2) == "kw" else 1)
    else:
        m, text = _take(r"(\d+(?:[.,]\d+)?)\s*kcal(?:/h)?\b", text)
        if m:
            rate = _num(m.group(1)) / KCAL_PER_M3
        m, text = _take(r"(\d+(?:[.,]\d+)?)\s*m3\s*/\s*h\b", text)
        if m:
            rate = _num(m.group(1))
    hours = None
    m, text = _take(r"(\d+(?:[.,]\d+)?)\s*(?:h|hs|hrs|horas|hours)\b", text)
    if m:
        hours = _num(m.group(1))
    m, text = _take(r"(\d+(?:[.,]\d+)?)\s*(?:min|mins|minutos|minutes)\b", text)
    if m:
        hours = (hours or 0) + _num(m.group(1)) / 60
    name = " ".join(text.split())
    row = match(name, table)
    if row is None and rate is None and per_year is None:
        hint = "'1 pump 750w 2h'" if kind == "elec" else "'1 heater 3000kcal 4h'"
        return {"line": line.strip(), "error": f"unknown appliance: give its rating and hours (e.g. {hint})"}
    if per_year is not None:
        amount, r_used, h_used, duty = per_year / 365 * DAYS_MONTH, None, None, None
    else:
        r_used = rate if rate is not None else row["rate"]
        h_used = hours if hours is not None else (row["hours_per_day"] if row else None)
        if h_used is None:
            return {"line": line.strip(), "error": "hours per day missing"}
        duty = row["duty"] if row else 1.0
        amount = r_used * h_used * duty * DAYS_MONTH / (1000 if kind == "elec" else 1)
    return {
        "line": line.strip(), "key": row["key"] if row else name, "count": count,
        "rate": r_used, "hours": h_used, "duty": duty, "amount": amount * count,
        "assumed": [k for k, v in (("rating", rate), ("hours", hours)) if v is None and per_year is None],
        "note": row["notes"] if row else "",
    }


def match(name, table):
    if not name:
        return None
    best = None
    for r in table:
        for a in r["aliases"] + [r["key"]]:
            if name == a or re.search(r"\b" + re.escape(a) + r"\b", name):
                if best is None or len(a) > best[0]:
                    best = (len(a), r)
    return best[1] if best else None


def compare(items, bill=None, days=None, kind="elec", estimated_bill=False):
    est = sum(i["amount"] for i in items if "error" not in i)
    out = {"estimate_month": round(est, 1)}
    if bill:
        bill_month = bill / (days or DAYS_MONTH) * DAYS_MONTH
        gap = bill_month - est
        out.update(bill_month=round(bill_month, 1), gap_month=round(gap, 1))
        if kind == "elec":
            out["gap_continuous"] = f"about {round(gap * 1000 / (DAYS_MONTH * 24))} W running all the time"
        else:
            out["gap_continuous"] = f"about {gap / DAYS_MONTH:.2f} m3 a day ({gap / DAYS_MONTH * KCAL_PER_M3 / 24:.0f} kcal/h nonstop)"
        ratio = bill_month / est if est else float("inf")
        if ratio > 1.3:
            out["level"], out["verdict"] = "high", (GAS_HIGH if kind == "gas" else ELEC_HIGH)
        elif ratio < 0.7:
            out["level"], out["verdict"] = "low", LOW
        else:
            out["level"], out["verdict"] = "ok", OK
        if estimated_bill:
            out["verdict"] += " NOTE: the bill is an estimate, not a reading: compare again with the next real reading."
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", nargs="?", help="appliance list (default stdin)")
    ap.add_argument("--gas", action="store_true", help="natural gas (m3) instead of electricity (kWh)")
    ap.add_argument("--bill", type=float, help="kWh or m3 on the bill")
    ap.add_argument("--days", type=float, help="days of the bill period (default 30)")
    ap.add_argument("--estimated-bill", action="store_true", help="the bill was estimated, not read")
    ap.add_argument("--price", type=float, help="all-in price per unit from the bill (total / kWh or m3)")
    ap.add_argument("--band-limit", type=float, default=400,
                    help="electricity: kWh/month where the next band starts (Edenor R2->R3: 400; 0 to skip)")
    ap.add_argument("--list", action="store_true", help="print the known appliances")
    a = ap.parse_args(argv)
    kind = "gas" if a.gas else "elec"
    unit = UNIT[kind]
    table = load_table(kind=kind)
    if a.list:
        ru = "W" if kind == "elec" else "m3/h"
        for r in table:
            print(f"{r['key']:<20} {r['rate']:>8.3g} {ru:<5} {r['hours_per_day']:>5.2f} h/day  duty {r['duty']:.2f}  ({', '.join(r['aliases'])})")
        return 0
    lines = open(a.file, encoding="utf-8").read().splitlines() if a.file else sys.stdin.read().splitlines()
    items = [i for i in (parse_line(l, table, kind) for l in lines) if i]
    ok = sorted((i for i in items if "error" not in i), key=lambda i: -i["amount"])
    total = sum(i["amount"] for i in ok) or 1
    print(f"{'appliance':<24}{unit + '/month':>11}{'share':>7}" + (f"{'ARS/month':>12}" if a.price else "") + "  assumed")
    for i in ok:
        print(f"{(str(i['count']) + ' x ' + i['key']):<24}{i['amount']:>11.1f}{i['amount'] / total:>7.0%}"
              + (f"{i['amount'] * a.price:>12,.0f}" if a.price else "") + "  " + ", ".join(i["assumed"]))
    for i in items:
        if "error" in i:
            print(f"?? {i['line']}: {i['error']}")
    keys = {i["key"] for i in ok}
    if "gas_water_heater_use" in keys and "gas_pilot" not in keys:
        print("hint: if the water heater has a pilot flame that stays lit, add a line 'piloto' (~15 m3/month).")
    r = compare(ok, a.bill, a.days, kind, a.estimated_bill)
    print(f"\nestimate: {r['estimate_month']} {unit}/month")
    if "verdict" in r:
        print(f"bill: {r['bill_month']} {unit}/month; gap {r['gap_month']} {unit}/month ({r['gap_continuous']})")
        print("verdict:", r["verdict"])
    if kind == "elec" and a.band_limit:
        level = r.get("bill_month", r["estimate_month"])
        if level > a.band_limit * 0.9:
            print(f"band: {level:.0f} kWh/month is near or over {a.band_limit:.0f}: crossing it raises the fixed charge for the whole month.")
    print("Typical values are estimates; a plug-in meter (electricity) or the gas meter itself settles it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
