#!/usr/bin/env python3
"""Turn a log of meter readings (gas m3 or electricity kWh) into rates per
interval, so a home's use can be diagnosed from a few photos of the meter:
pilot-only overnight, a leak test with everything off, one shower, one meal,
then a week at the same hour.

Stdlib only. Input CSV (the person's own log lives under private/, never in git):
    time,reading,tag
    2026-11-27 23:00,1234.567,start
    2026-11-28 07:00,1234.731,pilot only
    2026-11-28 07:30,1234.731,all off
    2026-11-28 07:45,1234.952,shower
The tag names what was running BETWEEN the previous reading and this one.
Usage:
    python3 tools/energy/meter_log.py log.csv [--unit m3] [--price 200]
"""
import argparse, csv, sys
from collections import defaultdict
from datetime import datetime

FORMATS = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y %H:%M:%S")


def parse_time(s):
    for f in FORMATS:
        try:
            return datetime.strptime(s.strip(), f)
        except ValueError:
            pass
    raise ValueError(f"time not understood: {s!r} (use 2026-11-28 07:30)")


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(l for l in f if l.strip() and not l.startswith("#")):
            rows.append((parse_time(r["time"]), float(r["reading"].replace(",", ".")), (r.get("tag") or "").strip()))
    rows.sort()
    return rows


def intervals(rows):
    """List of dicts, one per consecutive pair; flags a reading that goes down."""
    out = []
    for (t0, v0, _), (t1, v1, tag) in zip(rows, rows[1:]):
        hours = (t1 - t0).total_seconds() / 3600
        used = v1 - v0
        out.append({"start": t0, "end": t1, "hours": hours, "used": used, "tag": tag,
                    "per_hour": used / hours if hours else 0.0, "error": "reading went down" if used < 0 else ""})
    return out


def summary(ivs):
    by = defaultdict(lambda: [0.0, 0.0])
    for i in ivs:
        if not i["error"]:
            by[i["tag"]][0] += i["used"]
            by[i["tag"]][1] += i["hours"]
    total_used = sum(v[0] for v in by.values())
    total_hours = sum(v[1] for v in by.values())
    return {"by_tag": {k: {"used": u, "hours": h, "per_hour": u / h if h else 0.0} for k, (u, h) in by.items()},
            "per_day": total_used / total_hours * 24 if total_hours else 0.0,
            "hours": total_hours}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file")
    ap.add_argument("--unit", default="m3", help="m3 (gas) or kWh (electricity)")
    ap.add_argument("--price", type=float, help="price per unit, to show the monthly cost of each rate")
    a = ap.parse_args(argv)
    ivs = intervals(load(a.file))
    u = a.unit
    print(f"{'from':<17}{'to':<17}{'hours':>7}{'used ' + u:>11}{u + '/h':>9}  tag")
    for i in ivs:
        print(f"{i['start']:%Y-%m-%d %H:%M}  {i['end']:%Y-%m-%d %H:%M}  {i['hours']:>6.2f}{i['used']:>11.3f}{i['per_hour']:>9.4f}  {i['tag']}"
              + (f"  !! {i['error']}" if i["error"] else ""))
    s = summary(ivs)
    print(f"\nby tag ({u}/h, and what that rate costs if it ran all month):")
    for tag, v in sorted(s["by_tag"].items(), key=lambda kv: -kv[1]["per_hour"]):
        month = v["per_hour"] * 24 * 30
        print(f"  {tag or '(no tag)':<20}{v['per_hour']:>9.4f} {u}/h  -> {month:>7.1f} {u}/month"
              + (f"  ~{month * a.price:,.0f}/month" if a.price else ""))
        if tag.lower() in ("all off", "todo apagado", "leak test") and v["used"] > 0:
            print("    !! the meter moved with everything off: possible LEAK. Close the main valve and call a licensed gas fitter"
                  " (electricity: something hidden is drawing power).")
    if s["hours"] >= 24:
        print(f"\naverage over {s['hours']:.0f} h: {s['per_day']:.3f} {u}/day = {s['per_day'] * 30:.1f} {u}/month")
    return 0


if __name__ == "__main__":
    sys.exit(main())
