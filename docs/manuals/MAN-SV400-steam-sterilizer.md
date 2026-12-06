# MAN-SV400: Steriq SV-400 Steam Sterilizer, Service Manual

Document ID: MAN-SV400 · Revision F · Applies to: Steriq SV-400 (site units SV-1 to SV-6) · Manufacturer: Steriq

> **FICTIONAL DEMO DOCUMENT.** Steriq, the SV-400 sterilizer, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **Pressure vessel and steam.** The chamber and jacket hold steam under pressure. Steam and hot surfaces cause severe burns.

1.2 **The door interlock is never bypassed.** The interlock holds the door locked while chamber pressure is more than 0.5 psi above room pressure. Do not jumper the door switch, force the door, or use the service key to open a door that the interlock is holding. If the door will not unlock, the chamber is still under pressure or the interlock has failed. Follow section 3.5.

1.3 **Lockout before service** (POL-ENG-002). Before opening any steam line, the steam trap, or the door mechanism:

1. Finish or abort the cycle and let the chamber vent.
2. Close the steam supply valve and lock it.
3. Switch off and lock the electrical disconnect.
4. Open the jacket drain and wait until the jacket and chamber gauges both read zero.
5. Wait until the chamber wall is below 50 degrees C.
6. Try the door and the controls to confirm nothing is live.

1.4 Wear heat-resistant gloves and a face shield when opening the door or the drain after a failed cycle.

## 2. Fault codes

| Code | Meaning | Most likely causes, in order |
|---|---|---|
| F-21 | Door seal fault. The door will not seal | Door gasket torn or out of its groove; debris in the groove; door out of alignment |
| F-30 | Vacuum leak test failed | Chamber drain screen clogged; door gasket worn; leaking fitting or valve |
| F-44 | Sterilization temperature not reached | Steam supply pressure low; steam trap failed; drain blocked |
| BD-FAIL | Bowie-Dick air removal test failed (logged by Sterile Processing) | Vacuum pump check valve sticking; air leak; wet steam |

## 3. Troubleshooting

### 3.1 F-21 door seal

1. Lock out (section 1.3).
2. Inspect the gasket around the full door opening for tears, flat spots and places where it has rolled out of the groove.
3. Replace a damaged gasket (section 4.1), part SQ-4012.
4. Run a vacuum leak test and a Bowie-Dick test before releasing the sterilizer.

### 3.2 F-30 vacuum leak test

The sterilizer fails the test when the leak rate is more than 1.0 mmHg per minute over the 10-minute hold.

1. Remove and clean the chamber drain screen, part SQ-4071. Lint on the screen is the most common cause.
2. Inspect the door gasket.
3. Repeat the test. If it still fails, check the fittings on the chamber and vacuum line with leak detector fluid.

### 3.3 F-44 temperature not reached

The sterilize setpoint is 132 degrees C (270 degrees F).

1. Read the steam supply gauge at the sterilizer. It must read 50 to 80 psi. If it is low, call the Central Plant. This is a plant problem, not a sterilizer fault.
2. If supply pressure is normal, check the steam trap. A trap that is cold or blowing live steam has failed. Replace it, part SQ-4050, under lockout.
3. Run a test cycle with a biological indicator before releasing the sterilizer.

### 3.4 Bowie-Dick failure

1. Repeat the test once with a new test pack in an empty chamber.
2. If the second test fails, take the sterilizer out of service.
3. Clean or replace the vacuum pump check valve and run a vacuum leak test.
4. The sterilizer returns to service only after a passing Bowie-Dick test.

### 3.5 Door will not unlock

1. Read the chamber pressure gauge. If it is above zero, wait. Do not force the door.
2. If the gauge reads zero and the door stays locked, lock out (section 1.3) and call the Clinical Engineering Manager. The interlock is repaired, never bypassed.

## 4. Replacement procedures

### 4.1 Door gasket, part SQ-4012

1. Lock out (section 1.3).
2. Pull the old gasket out of the groove, starting at the top center.
3. Clean the groove with a plastic scraper and a damp cloth. Do not use metal tools. A scratched groove cuts the next gasket.
4. Press the new gasket in dry, starting at the four corners and then working along each side. Do not stretch it.
5. Close the door and run a vacuum leak test, then a Bowie-Dick test.

**Gasket life.** A gasket is replaced every 12 months as scheduled maintenance. A gasket that fails in less than 6 months is a sign of another problem. Check the door hinge alignment and inspect the groove for scratches and burrs before fitting another gasket, and report it to the Clinical Engineering Manager.

## 5. Planned maintenance

Interval: every 3 months.

1. Clean the chamber drain screen.
2. Inspect the door gasket and the door hinges.
3. Check the steam trap and the safety valve.
4. Run a vacuum leak test.
5. Replace the door gasket at every fourth PM (every 12 months).
6. Verify the chamber temperature against a reference thermometer. It must read within 1 degree C at 132 degrees C.

## 6. Return to service

After any repair to the door, gasket, steam trap or vacuum system: a passing vacuum leak test, then a passing Bowie-Dick test. Sterile Processing runs a biological indicator in the first load.

## 7. Parts

| Part | Description |
|---|---|
| SQ-4012 | Door gasket |
| SQ-4050 | Steam trap |
| SQ-4071 | Chamber drain screen |

## 8. Specifications

Sterilize temperature: 132 degrees C. Steam supply: 50 to 80 psi. Vacuum leak test limit: 1.0 mmHg per minute. Warranty: 2 years.
