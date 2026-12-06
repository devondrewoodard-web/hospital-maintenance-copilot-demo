# MAN-IP200: Corvane IP Series Infusion Pumps, Service Manual

Document ID: MAN-IP200 · Revision D · Applies to: Corvane IP-200 and IP-150 · Manufacturer: Corvane Medical

> **FICTIONAL DEMO DOCUMENT.** Corvane Medical, the IP-200 and IP-150 pumps, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 Never service a pump while it is connected to a patient. The unit moves the infusion to another pump first.

1.2 Never disable, mute or widen an alarm to stop nuisance alarms. Find the cause.

1.3 A pump that is suspected in a dosing error is sequestered and is not tested or opened (POL-ENG-003 section 4).

1.4 The pumping mechanism module is sealed at the factory. Do not open it. It is exchanged through the Corvane depot.

1.5 After any repair the pump passes the full performance check in section 6 before it goes back to a unit.

## 2. Alarm and fault codes

| Code | Model | Meaning | Most likely causes, in order |
|---|---|---|---|
| A-03 | IP-200, IP-150 | Door open | Door not closed on the set; door latch assembly cracked or worn |
| A-07 | IP-200 | Air in line | Air in the tubing; air-in-line sensor dirty; sensor failed |
| A-12 | IP-200, IP-150 | Downstream occlusion | Closed clamp or kinked tubing; set loaded incorrectly; downstream pressure reading out of tolerance |
| A-21 | IP-200, IP-150 | Low battery | Pump left unplugged; battery pack at end of life |
| E-90 | IP-200 | System fault, infusion stopped | Main board or pumping mechanism fault. Not field-repairable |
| E-95 | IP-150 | Pressure sensor out of range | Downstream pressure sensor failed |

Codes that start with A are alarms the user can clear. Codes that start with E are faults that need service.

## 3. Troubleshooting

### 3.1 A-12 downstream occlusion

1. Read the alarm history in service mode (hold the Mute and Power keys for 5 seconds). Note how many A-12 alarms are logged and when.
2. Inspect the door, the pumping fingers and the tubing channel for dried fluid or damage. Clean with a soft cloth and water.
3. Load a new test administration set. Run the occlusion pressure test in section 6.3.
4. If the alarm triggers inside the tolerance band, the pump has no fault. Record "no fault found" and ask the unit to review set loading with staff.
5. If the alarm triggers outside the tolerance band, recalibrate the downstream pressure reading: service mode menu 4, "Pressure cal", and follow the prompts with the test gauge connected. Repeat the test in section 6.3.
6. For an IP-150, also follow Appendix B (service bulletin SB-150-09).

### 3.2 A-21 low battery

1. Charge the pump on AC power for 8 hours.
2. Run the battery capacity test in section 6.4.
3. Replace the battery pack if the pump fails the test, or if the pack is more than 4 years old. IP-200: part CV-2110. IP-150: part CV-1510.

### 3.3 A-03 door open

Check that the door closes with a click and holds against a light pull. If the latch is cracked, loose or worn, replace the door latch assembly. IP-200: part CV-2207. IP-150: part CV-1520. The latch is held by two screws tightened to 0.5 N·m.

### 3.4 A-07 air in line (IP-200)

1. Clean the air-in-line sensor faces with a swab and 70 percent isopropyl alcohol. Let it dry.
2. Run the air detection test: load the test set with a 100 microliter air bubble. The pump must alarm A-07 and stop.
3. If the pump does not alarm, or alarms with no air present after cleaning, replace the air-in-line sensor, part CV-2215.

### 3.5 E-90 system fault (IP-200)

E-90 is not repaired in the shop. Record the fault sub-code shown in service mode. If the pump is under warranty, open a warranty claim and send it to the Corvane depot. If it is out of warranty, order a depot exchange of the pumping mechanism module, part CV-2300. Issue a loaner to the unit.

### 3.6 E-95 pressure sensor out of range (IP-150)

Replace the downstream pressure sensor, part CV-1515, then calibrate (section 3.1 step 5) and run the full performance check.

### 3.7 Physical damage

A dropped pump is inspected for cracks in the housing and door. Replace a cracked IP-200 front housing with part CV-2240. Run the full performance check, because a drop can shift the pressure calibration.

## 4. Planned maintenance

Interval: every 12 months.

1. Inspect the housing, door, latch, pole clamp, power cord and keypad.
2. Clean the tubing channel and sensors.
3. Run the full performance check in section 6.
4. Check the battery pack date. Replace a pack more than 4 years old.
5. Confirm the drug library version matches the pharmacy's current version. Report a mismatch to the Clinical Engineering Manager. Do not load a library yourself.
6. Attach the PM sticker with the next due month.

## 5. Specifications

| Item | IP-200 | IP-150 |
|---|---|---|
| Flow rate range | 0.1 to 1,200 mL/h | 1 to 999 mL/h |
| Flow accuracy | Within 5 percent | Within 5 percent |
| Downstream occlusion alarm setting | Low 5 psi, Medium 10 psi (default), High 15 psi | Low 5 psi, Medium 10 psi (default), High 15 psi |
| Battery run time, new pack, at 125 mL/h | 4 hours or more | 3 hours or more |
| Warranty | 5 years | 3 years |

## 6. Performance check

6.1 **Visual and self-test.** Power on. The self-test must finish with no codes.

6.2 **Flow accuracy.** Run at 100 mL/h for 30 minutes into a graduated cylinder. The volume collected must be between 47.5 and 52.5 mL.

6.3 **Occlusion pressure.** Connect the test gauge downstream. Run at 100 mL/h and close the downstream clamp. At the Medium setting the pump must alarm A-12 between 8 and 12 psi. The tolerance at any setting is plus or minus 2 psi.

6.4 **Battery capacity.** From a full charge, run on battery at 125 mL/h. An IP-200 fails if it runs less than 2 hours before A-21. An IP-150 fails if it runs less than 1.5 hours.

6.5 **Alarms.** Confirm the door open, air in line (IP-200) and occlusion alarms sound and show on the display.

6.6 **Electrical safety.** Run the electrical safety test and record the readings on the work order.

## 7. Parts

| Part | Description | Fits |
|---|---|---|
| CV-2110 | Battery pack | IP-200 |
| CV-2207 | Door latch assembly | IP-200 |
| CV-2215 | Air-in-line sensor | IP-200 |
| CV-2240 | Front housing | IP-200 |
| CV-2300 | Pumping mechanism module, depot exchange only | IP-200 |
| CV-1510 | Battery pack | IP-150 |
| CV-1515 | Downstream pressure sensor | IP-150 |
| CV-1520 | Door latch assembly | IP-150 |

## Appendix A. Service mode

Hold Mute and Power for 5 seconds. Menu 1 shows alarm history, menu 2 shows software and drug library versions, menu 3 runs the self-test, menu 4 holds calibration. Service mode cannot be entered while an infusion is running.

## Appendix B. Service bulletin SB-150-09

**Subject:** Nuisance A-12 downstream occlusion alarms on the IP-150. **Issued:** 2024-10-07. **Type:** Service bulletin. This is not a recall, and pumps stay in service.

B.1 **Background.** The downstream pressure sensor (part CV-1515) in some IP-150 pumps drifts with age. The pump then reads a higher pressure than is present and alarms A-12 with no occlusion.

B.2 **Action on any A-12 report with no clamp, kink or set loading cause.** Recalibrate the downstream pressure sensor (section 3.1 step 5), run the occlusion pressure test (section 6.3), and write "recalibrated per SB-150-09" on the work order.

B.3 **If A-12 comes back on the same pump within 30 days of that recalibration.** Do not recalibrate again. Replace the downstream pressure sensor, part CV-1515, calibrate, and run the full performance check. Write "sensor replaced per SB-150-09" on the work order.

B.4 **If A-12 comes back after more than 30 days.** Treat it as a new report and start again at B.2.

B.5 **Stock.** Keep at least 4 sensors, part CV-1515, in the CE shop while this bulletin is open.
