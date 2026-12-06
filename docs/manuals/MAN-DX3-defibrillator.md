# MAN-DX3: Halcyra DX-3 Defibrillator, Service Manual

Document ID: MAN-DX3 · Revision B · Applies to: Halcyra DX-3 · Manufacturer: Halcyra Systems

> **FICTIONAL DEMO DOCUMENT.** Halcyra Systems, the DX-3 defibrillator, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **High voltage.** The energy storage capacitor holds up to 2,100 volts. Do not open the high-voltage compartment. It is serviced only at the Halcyra depot.

1.2 Discharge only into the test load or the built-in test port. Never discharge with pads or paddles held together or in the open air.

1.3 A crash cart is never left without a ready defibrillator. Before you take a DX-3 off a cart, put a CE spare on the cart and confirm the spare shows a green check mark.

1.4 A defibrillator used in an event where a patient was harmed is sequestered and is not tested (POL-ENG-003 section 4).

## 2. Readiness indicator

The unit staff check the readiness indicator every day and record it on the crash cart checklist.

- **Green check mark:** the last automatic self-test passed. The unit is ready.
- **Red X:** the unit is not ready. Read the status code on the display.

The DX-3 runs its automatic self-test at 03:00 every day while it is plugged in.

## 3. Status codes

| Code | Meaning | Action |
|---|---|---|
| S-01 | Battery low or failed | Section 4.1 |
| S-05 | Energy delivery self-test failed | Section 4.2. Depot repair |
| S-08 | Pads expired or not connected | Section 4.3 |
| S-12 | Printer fault | Section 4.4 |

A red X with S-01 or S-05 is Priority 1 until a ready spare is on the cart. S-08 is Priority 2. S-12 is Priority 3 (POL-ENG-001 Rule 3).

## 4. Troubleshooting

### 4.1 S-01 battery

1. Confirm the unit has been plugged in. A unit left unplugged for days will show S-01 with a healthy battery.
2. Charge for 4 hours and run the battery capacity test from the service menu.
3. Replace the battery, part DX-BAT-2, if capacity is below 80 percent, or if the battery is more than 2 years old.
4. Run the energy test in section 6.2 on battery power.

### 4.2 S-05 energy delivery

S-05 is not repaired in the shop. Do not open the unit. Leave the CE spare on the cart, tag the failed unit, and send it to the Halcyra depot. If it is under warranty, open a warranty claim. When it returns, run the full performance check before it goes back on a cart.

### 4.3 S-08 pads

Check the expiry date printed on the pad pouch and that the pad connector is plugged in. Replace expired pads with part DX-PAD-A from central supply. Do not open the pouch to inspect the pads. Opened pads dry out.

### 4.4 S-12 printer

Check for paper and a paper jam. Clean the print head with the cleaning card. If the print is still faint or missing, replace the printer head, part DX-PRN.

## 5. Planned maintenance

Interval: every 6 months.

1. Inspect the case, cables, paddles, pad connector and the cart mount.
2. Check the pad expiry date and the battery date.
3. Run the performance check in section 6.
4. Confirm the daily self-test log shows a pass for each of the last 7 days.
5. Attach the PM sticker.

## 6. Performance check

6.1 **Self-test.** Run the manual self-test. Green check mark.

6.2 **Energy.** Set 200 joules and discharge into the test load. The delivered energy must be between 170 and 230 joules (within 15 percent).

6.3 **Charge time.** On battery power the unit charges to 200 joules in 8 seconds or less.

6.4 **Synchronized mode.** With the ECG simulator, the sync marker appears on each R wave.

6.5 **Pacing.** Output is within 10 percent of the set current at 40 and 100 milliamps.

6.6 **Electrical safety.** Record the readings on the work order.

## 7. Parts

| Part | Description | Stocked |
|---|---|---|
| DX-BAT-2 | Battery | CE shop |
| DX-PRN | Printer head | CE shop |
| DX-PAD-A | Adult pads, pair | Central supply |

## 8. Specifications

Energy range: 2 to 200 joules, biphasic. Battery: 2 years service life. Warranty: 4 years.
