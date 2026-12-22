# tools/energy: is my electricity or gas use normal?

Offline, stdlib-only helpers that turn what a person says ("6 led 9w 5h", "heladera", "calefon", "piloto") and what their meter shows into numbers, so an assistant can tell whether a bill is normal, where the energy goes and whether something looks like a fault or a leak. A model only phrases the answer; the numbers come from here.

## Files

| file | what |
|---|---|
| `estimate.py` | monthly kWh (electricity) or m3 (natural gas, `--gas`) from a free-text list of appliances; compares with the bill and flags a gap over 30% (gas: safety steps first) |
| `meter_log.py` | rates per interval from a CSV of meter readings (`time,reading,tag`): pilot-only nights, leak tests, one shower, daily readings |
| `appliances.csv` | typical ratings with their source per row (Argentina: ENRE/ENReGE appliance table; gas from a 2018 UNSAM study and ENARGAS's estimator; 9,300 kcal/m3 billing conversion). Hours per day are our defaults and are overridden by what the person says |
| `test_energy.py` | self-test with synthetic data |

## Use

```
python3 tools/energy/estimate.py list.txt --bill 320 --days 30 --price 150
python3 tools/energy/estimate.py --gas list.txt --bill 45 --estimated-bill
python3 tools/energy/estimate.py --list [--gas]
python3 tools/energy/meter_log.py log.csv --unit kWh
python3 tools/energy/test_energy.py
```

Line syntax (Spanish or English): an optional count, a name from `appliances.csv` (or any name plus a rating), then any of `9w`, `1,5kw`, `3000kcal`, `0.3m3/h`, `5h`, `30min`, `420kwh/year` (an energy label). Unknown names need a rating and hours.

## Method (how a person diagnoses a home with these)

1. **List what runs.** The estimate shows the big items and the gap to the bill. In Argentina's Edenor tariff the band jumps at 400 kWh a month (`docs/UTILITIES_AR.md` s.2), so the tool warns near it.
2. **Read the meters at fixed times.** Electricity and gas at the same hour every day (midnight works), with a note of what was used that day. On a disc meter, check whether the last drum is tenths of a kWh before logging: it can look almost like the others (a slightly different shade, no red, no decimal point) and may have a fine graduated scale beside it that the others lack. Test it: one day's use read as whole kWh should be near the bill's kWh per day (kWh billed / days); if it comes out about ten times higher, the last digit is tenths (seen on one meter in Buenos Aires, 2026; not checked against a maker's manual). Read with the tenths, one day is still the shortest useful interval for a small load; a gas meter with one red drum reads tenths of m3, so a pilot-only reading needs about a day. Many gas meters also have a small dial with one needle that turns far faster than the red drum: time one full turn to get a small rate (pilot) in minutes, and calibrate it once by counting the needle's turns while the red drum moves one step with the burner on (the dial's label alone may be unclear). On an old meter the drums can stall or slip: one register was seen to go back a few tenths on the red drum (black digits unchanged, photos in that order) and then stay still for most of a day with a pilot lit, while the needle still turned forward. Photograph every reading; when a reading goes down, keep it as a note, check the photo order, and trust the needle over the drum for small amounts (seen on one meter in Buenos Aires, 2026; not checked against a maker's manual).
3. **Isolate.** A night with only the always-on loads gives the base load; a day out with only the gas pilot lit gives the pilot's rate; everything off must leave the meter still (leak test).
4. **Change one thing per week** and keep the weekly log, so each saving is measured, not guessed.
5. **Several homes on one property:** first find which meter is yours (the number on the bill, or switch on a kettle and see which meter speeds up).

## Measuring one machine at a time, and finding a leak

What a device really draws, without any tool but the meter and a phone, so a saving is measured and not guessed (computers that sleep,
servers, a fridge, anything always on). Shut computers down cleanly before cutting their power; an hour off does a closed fridge no harm.

1. **The quick reading (a minute, not an hour).** Every meter states its constant on its plate: a disc meter in turns per kWh
   (`rev/kWh`, e.g. 600), an electronic one in LED blinks per kWh (`imp/kWh`, e.g. 1000). Time some turns or blinks with a phone:
   **watts = 3,600,000 / (constant x seconds per turn or blink)**. 600 rev/kWh and one turn in 60 s = 100 W; 1000 imp/kWh and one blink
   every 36 s = 100 W. Time several turns for a small load: the error is in the start and stop, not in the meter.
2. **Everything off: the leak test.** Switch off every circuit at the panel (or unplug everything) and watch for 5 to 10 minutes: the disc
   must stand still, the LED must stop blinking. If it moves, something still draws: switch the circuits back on one at a time to find
   which, then the devices on that circuit. A reading with everything unplugged, or a residual-current breaker that trips, is a fault in
   the wiring, not a device: call an electrician (the electrical-work guide of bridgeai, `aibridge/electricidad/troubleshooting-common-cases.md`,
   covers how a qualified person diagnoses it). Stop there; do not open the meter or the panel yourself.
3. **One machine alone.** Only that machine on, everything else as in step 2. Read it in each of its states: asleep, awake and idle,
   working. The quick reading of step 1 for each, then **about an hour** on the meter's tenths with exact times for the one you will base
   savings on (log it with `meter_log.py`, tag each interval with the machine and its state). Then the next machine.
4. **The saving.** Hours asleep x (watts awake - watts asleep) / 1000 = kWh saved. Hours asleep come from the machine itself (a server's
   own logs, an assistant that sleeps it); the watts from steps 1-3. Nothing is assumed from a table once it is measured.
5. **Cross-check with the bill.** The base load (everything that stays on) x 24 x days should be well under the billed kWh; if it is near,
   the base load is the place to save, and a band limit (`docs/UTILITIES_AR.md` s.2) may be close.

## Privacy

A person's appliance list and meter log are personal: keep them under `private/` (git-ignored), never in this folder.

## Other countries

The code is country-neutral; `appliances.csv` and the band warning are Argentine. For another country add rows with that country's official source (or a second CSV) and pass the local band limit with `--band-limit` (0 disables it).
