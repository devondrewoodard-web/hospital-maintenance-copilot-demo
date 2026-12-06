# MAN-GN750: Ostrand GN-750 Emergency Generator and TS-40 Transfer Switch, Service Manual

Document ID: MAN-GN750 · Revision C · Applies to: Ostrand GN-750 (GEN-1 to GEN-3) and Ostrand TS-40 (ATS-1 to ATS-6) · Manufacturer: Ostrand Power

> **FICTIONAL DEMO DOCUMENT.** Ostrand Power, the GN-750 generator, the TS-40 transfer switch, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **The generator starts without warning.** In AUTO it starts whenever normal power is lost or a transfer switch calls for it.

1.2 **The emergency stop and the engine protections are never bypassed.** Do not jumper the overcrank, overspeed, low oil pressure or high coolant temperature shutdowns to get a generator running.

1.3 **Transfer switches are electricians' work.** Only an electrician opens a TS-40 enclosure. Arc flash protective equipment is required. Use the bypass-isolation handle and the written switching procedure.

1.4 Batteries give off hydrogen. No sparks or open flame near the batteries. Wear eye protection.

## 2. Lockout before any engine or battery work

1. Turn the generator controller to OFF.
2. Lock the controller in OFF and tag it.
3. Switch off the battery charger.
4. Disconnect the battery negative cable first, then the positive.
5. Tell the House Supervisor that the generator is out of service (POL-ENG-005 section 2).

To restore: connect positive first, then negative. Switch the charger on. Remove the lock. Return the controller to AUTO only after the test in section 4.

## 3. Fault codes

| Code | Unit | Meaning | Most likely causes, in order |
|---|---|---|---|
| G-02 | GN-750 | Overcrank. The engine did not start | Starting batteries weak or failed; fuel problem (low level, clogged filter, air in the lines); starter motor fault |
| G-07 | GN-750 | Low coolant level | Loose hose clamp; leaking hose; radiator leak |
| G-15 | GN-750 | Battery charger fault | Charger failed; charger breaker open |
| T-22 | TS-40 | Failed to retransfer to normal power | Retransfer timer setting lost; controller fault; normal source not within limits |

### 3.1 G-02 overcrank

The controller tries three cranks of 10 seconds each, with 10 seconds of rest between them. If the engine has not started, it locks out on G-02.

1. Place the controller in OFF and lock out (section 2). Do not keep cranking.
2. Load test each starting battery. Under the test load for 15 seconds, a 12 volt battery must hold 9.6 volts or more.
3. Replace failed batteries as a pair, part GN-BAT-31. Never mix an old battery with a new one.
4. If the batteries pass, check the fuel level, the fuel filter (part GN-F750), and bleed air from the fuel lines.
5. If batteries and fuel are good, the starter is suspect. Call Ostrand service.
6. Run the return to service test in section 4.

### 3.2 G-15 battery charger fault

Check the charger breaker. Measure the float voltage at the batteries. On the 24 volt system it must be 27.0 to 27.6 volts. Replace a failed charger, part GN-CHG-10. The generator stays available while the charger is replaced, but the batteries are not being charged, so do the repair the same day.

### 3.3 G-07 low coolant level

With the engine cold, check hoses and clamps, tighten or replace as needed, and top off with the premixed coolant. Do not open the radiator cap on a hot engine.

### 3.4 T-22 failed to retransfer

1. Confirm normal power is present and within limits at the switch.
2. An electrician checks the retransfer time delay in the controller. The default is 5 minutes. The range is 0 to 30 minutes.
3. If the settings are blank or wrong, reload them from the saved settings file and test a transfer and retransfer.
4. If the controller will not hold settings, it needs replacing, part TS-CTRL-40, from Ostrand service.

## 4. Monthly load test and return to service test

The monthly test runs on the first Tuesday of the month at 06:00.

1. Tell the House Supervisor and Security before starting.
2. Start the test from a transfer switch so that the start signal and the transfer are both tested.
3. The generator must start and accept load within 10 seconds.
4. Run for at least 30 minutes at 30 percent of nameplate or more. For the 750 kW GN-750 that is at least 225 kW.
5. Every 5 minutes record voltage, frequency, load, oil pressure and coolant temperature.
6. Retransfer to normal power and let the engine run its 5 minute cooldown.
7. Confirm the controller is in AUTO and there are no alarms.

A generator that fails to start, fails to take load within 10 seconds, or shuts down during the test has failed. Record the PM as failed and open a P1 corrective work order (POL-ENG-004 section 6).

The same test, in full, is the return to service test after any repair.

## 5. Planned maintenance

- **Monthly:** the load test in section 4, plus a check of fuel level, oil level, coolant level, battery electrolyte and terminals, and the charger float voltage.
- **Every 12 months:** replace the fuel filter (part GN-F750) and the oil filter (part GN-OF750), change the oil, and sample the fuel.
- **Every 3 years:** replace the starting batteries, part GN-BAT-31, whether or not they have failed.

## 6. Parts

| Part | Description | Stocked |
|---|---|---|
| GN-BAT-31 | Starting batteries, pair | Central Plant storeroom |
| GN-F750 | Fuel filter | Central Plant storeroom |
| GN-OF750 | Oil filter | Central Plant storeroom |
| GN-CHG-10 | Battery charger | Central Plant storeroom |
| TS-CTRL-40 | Transfer switch controller | Ostrand service only |

## 7. Specifications

GN-750: 750 kW, 24 volt starting system, start and accept load within 10 seconds. Charger float voltage: 27.0 to 27.6 volts. TS-40: retransfer delay 5 minutes by default. Warranty: 5 years.
