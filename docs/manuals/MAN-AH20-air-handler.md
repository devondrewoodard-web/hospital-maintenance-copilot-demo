# MAN-AH20: Kelvane AH-20 Air Handling Unit, Service Manual

Document ID: MAN-AH20 · Revision D · Applies to: Kelvane AH-20 (site units AHU-1 to AHU-16) · Manufacturer: Kelvane Thermal

> **FICTIONAL DEMO DOCUMENT.** Kelvane Thermal, the AH-20 air handler, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **Lockout before entering the fan section** (POL-ENG-002). Switch off and lock the fan disconnect. The fan coasts for up to 3 minutes after power is removed. Wait until the wheel has stopped completely and confirm by sight before reaching in.

1.2 **The freeze stat and the access door switches are never bypassed.** A freeze stat that trips has protected the coil. Jumpering it risks a burst coil and a flooded unit.

1.3 **Critical care units.** AHU-7 serves the OR suite and AHU-8 serves the ICU. Before a planned shutdown of either, get the charge nurse's agreement and tell Infection Prevention. After any shutdown, verify the room pressure relationships before the area goes back to normal use (section 6).

1.4 Wear a dust mask and gloves when changing filters. Bag used filters at the unit.

## 2. Alarm codes

| Code | Meaning | Most likely causes, in order |
|---|---|---|
| SF-FAIL | Supply fan failure, no airflow | Fan belts broken or thrown; motor overload tripped; drive fault |
| HI-DP | Filter differential pressure high | Prefilters loaded; final filters loaded |
| FZ | Freeze stat trip, unit shut down | Preheat valve actuator failed; outside air damper stuck open; low heating water temperature |
| HI-DAT | High discharge air temperature | Chilled water valve stuck or actuator failed; chilled water supply warm |
| NOISE | Reported noise or vibration | Dry or worn fan bearings; loose belts; debris in the wheel |

## 3. Troubleshooting

### 3.1 SF-FAIL supply fan failure

1. Lock out (section 1.1).
2. Open the fan section. Look for broken belts and pieces of belt on the floor of the unit.
3. If the belts are intact, check the motor overload and the drive display for a fault.
4. Replace broken belts (section 4.1).
5. Before closing up, turn the fan by hand. It must turn freely with no rubbing.
6. Remove locks, restart, and confirm airflow at the controller.

### 3.2 HI-DP filter differential pressure

| Filter bank | Clean | Change at |
|---|---|---|
| Prefilters, MERV 8 | 0.25 in. w.c. | 0.8 in. w.c. |
| Final filters, MERV 14 | 0.5 in. w.c. | 1.4 in. w.c. |

Read each bank's gauge and change the bank that is at its limit. Prefilters: part KV-F08. Final filters: part KV-F14. The unit keeps running while filters are loaded, so HI-DP is Priority 3.

### 3.3 FZ freeze stat trip

The freeze stat trips at 38 degrees F and must be reset by hand at the unit.

1. Do not reset until you know why it tripped.
2. Check that the outside air damper closes fully when the unit is off. Free and lubricate a stuck linkage.
3. Check that the preheat valve opens on a call for heat. Replace a failed actuator, part KV-A220.
4. Inspect the coils for ice, bulged tubes and water on the floor of the unit.
5. Reset the freeze stat and restart. Watch the mixed air temperature for 15 minutes.

### 3.4 HI-DAT high discharge air temperature

Check the chilled water supply temperature at the coil. If it is normal, stroke the chilled water valve from the controller and watch the stem. Free a stuck stem. Replace a failed actuator, part KV-A220.

### 3.5 Noise

Lock out. Check belt tension and condition, bearing temperature and play, and look for debris in the wheel. Lubricate the bearings with two strokes of the grease gun. Do not over-grease.

## 4. Procedures

### 4.1 Changing fan belts, part KV-B48

Belts are supplied and fitted as a matched set of two. Never replace one belt of a pair.

1. Lock out (section 1.1).
2. Loosen the motor base bolts and slide the motor toward the fan to slacken the belts. Do not pry belts over the sheaves.
3. Inspect both sheaves. Check the grooves with a groove gauge. Replace a sheave with a shiny, dished or worn groove.
4. Fit the new matched set.
5. Check sheave alignment with a straightedge across both sheave faces. Misalignment must be no more than 1/16 inch per foot of center distance.
6. Tension the belts: 1/2 inch of deflection at mid-span with 6 to 8 pounds of force.
7. Tighten the motor base bolts. Turn the fan by hand through two full turns.
8. Remove locks and restart.
9. **Re-tension after 24 to 48 hours of running.** New belts stretch. Open a follow-up work order for the re-tension.

**Belt life.** A matched set normally lasts 2 to 3 years. Belts that fail in less than 12 months point to misalignment, worn sheaves, wrong tension or a missed re-tension. Check all four before fitting another set, and report repeated failures to the Chief Engineer.

### 4.2 Changing filters

The fan may stay running for a prefilter change on units with a side-access filter bank. Lock out for a final filter change. Fit filters with the airflow arrow pointing toward the fan. Check that no gaps are left between frames.

## 5. Planned maintenance

Interval: every 3 months.

1. Replace the prefilters, part KV-F08, at every PM.
2. Read and record the final filter differential pressure. Replace final filters at 1.4 in. w.c. or every 12 months.
3. Inspect belts, sheaves and belt tension.
4. Lubricate fan and motor bearings.
5. Stroke the dampers and valves from the controller.
6. Test the freeze stat before the heating season.
7. Clean the drain pan and check the trap.

## 6. Return to service in critical care areas

After any shutdown of AHU-7 or AHU-8:

1. Confirm airflow at the controller.
2. Verify each operating room is positive to the corridor by at least 0.01 in. w.c.
3. Tell the charge nurse the unit is back and record the readings on the work order.

## 7. Parts

| Part | Description |
|---|---|
| KV-B48 | Fan belt set, matched pair |
| KV-F08 | Prefilter MERV 8, case of 12 |
| KV-F14 | Final filter MERV 14 |
| KV-A220 | Valve actuator |

## 8. Specifications

Belt deflection: 1/2 inch at 6 to 8 pounds. Sheave alignment: within 1/16 inch per foot. Freeze stat: 38 degrees F, manual reset. Warranty: 2 years.
