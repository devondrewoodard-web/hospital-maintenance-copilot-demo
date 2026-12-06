# POL-ENG-001: Work Order Priority and Response

Document ID: POL-ENG-001 · Revision 6 · Effective 2026-07-01 · Owner: Director of Facilities and Clinical Engineering · Reviewed by: Patient Safety Officer

> **FICTIONAL DEMO DOCUMENT.** Demo Regional Medical Center, its staff, and every manufacturer, model and part number here are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Purpose

Priority is set by risk to patients and to life safety. It is not set by who is asking, how often they call, or how expensive the asset is.

## 2. Priorities and response targets

| Priority | Meaning | First response target | Coverage |
|---|---|---|---|
| P1 | Immediate risk to a patient or to life safety | 15 minutes | 24 hours, every day |
| P2 | Patient care or a clinical department is affected, and a workaround is holding | 2 hours | 24 hours, every day |
| P3 | Routine repair with no effect on patient care | End of the next business day | Weekdays |
| P4 | Planned maintenance | Completed in the due month | Weekdays |

First response means a technician has contacted the reporter or arrived at the asset. For every P1 the reporter also calls Engineering dispatch at extension 5111 (SITE-002 section 2).

## 3. Rules, applied in order

The first rule that matches sets the priority.

**Rule 1. Patient harm.** A patient was harmed or may have been harmed by equipment: **P1**. Hand off to Risk Management and follow POL-ENG-003 section 4. Do not troubleshoot the device.

**Rule 2. Life safety events.** Any of these is **P1** regardless of the asset's risk class:

- A person is trapped in an elevator.
- A medical gas area or master alarm shows low or high line pressure.
- An emergency generator fails to start, or a transfer switch fails to transfer or retransfer.
- The fire pump cannot run.
- Loss of airflow, a freeze stat trip, or high discharge air temperature on an air handler serving a critical care area. The critical care air handlers are AHU-7 (OR suite) and AHU-8 (ICU).

**Rule 3. Life-support devices** (ventilators, defibrillators, anesthesia workstations):

- The device fails while on a patient: **P1**.
- The device fails a readiness check or pre-use test and no ready spare has taken its place: **P1**. A crash cart or an operating room is without a working device.
- A fault is found before use, no patient is attached, and a ready spare is already in its place: **P2**.
- A secondary feature is faulty and the life-support function is intact (for example, a defibrillator printer): **P3**.

**Rule 4. High-risk assets** (bedside monitors, infusion pumps, chillers, generators, transfer switches, medical gas alarm panels, fire pump):

- Patient care or a clinical department's service is affected and no like-for-like spare is in place: **P2**. This includes a bedside monitor that is not shown at the central station.
- The device was swapped for a spare and tagged for repair, or the fault is minor and care is not affected: **P3**.

**Rule 5. Medium-risk assets** (sterilizers, elevators, air handlers outside critical care, boilers, imaging):

- The asset is down and a clinical department's service is affected: **P2**.
- The asset still runs, or another unit covers the work: **P3**.

**Rule 6. When unsure.** If two rules could apply, or a fact needed to choose is missing, use the higher priority and flag the work order for review by the CE or Facilities work desk.

The copilot does not choose the priority itself. It collects the facts these rules need, and the work order system applies the rules.

## 4. Worked examples

| Report | Priority | Rule |
|---|---|---|
| Bedside monitor shows network disconnected; the patient is not on the central station | P2 | 4 |
| Bedside monitor screen is black and the patient is attached | P2 | 4 |
| NIBP cuff leak message on a bedside monitor with a new cuff | P3 | 4 |
| Infusion pump alarms repeatedly; nurse swapped the pump and tagged it | P3 | 4 |
| Infusion pump stopped infusing and no spare pump is on the unit | P2 | 4 |
| Defibrillator fails its daily readiness check | P1 | 3 |
| Defibrillator fails its readiness check and a CE spare showing a green check mark is already on the cart | P2 | 3 |
| Defibrillator printer will not print | P3 | 3 |
| Ventilator shows a technical fault while on a patient | P1 | 3 |
| Ventilator fails a pre-use check in the equipment room and another ventilator is used | P2 | 3 |
| Anesthesia workstation fails its pre-use leak test | P1 | 3 |
| AHU-7 supply fan failure, OR suite getting warm | P1 | 2 |
| AHU-5 supply fan failure (3 Med-Surg) | P2 | 5 |
| High filter differential pressure on any air handler | P3 | 5 |
| Chiller trips on a fault code | P2 | 4 |
| Oxygen low pressure alarm at an area panel | P1 | 2 |
| Medical gas panel shows SENSOR FAULT | P2 | 4 |
| Bed elevator doors keep reopening | P2 | 5 |
| Elevator stopped with a passenger inside | P1 | 2 |
| Sterilizer aborts a cycle | P2 | 5 |
| Portable X-ray will not power up | P3 | 5 |
| A patient received the wrong dose and the pump is suspected | P1 | 1 |

## 5. What the reporter does while waiting

- **Bedside monitor not on the central station.** The bedside alarms still work. Keep the patient under direct observation according to the unit's protocol, or move the patient to a monitored bed, until CE confirms the bed is back on the central station.
- **Infusion pump fault.** Move the infusion to another pump, tag the failed pump "DO NOT USE" with the alarm code, and keep the administration set with the pump if a dosing error is suspected.
- **Defibrillator not ready.** Swap the cart's defibrillator with a CE spare now. Do not leave a crash cart without a ready defibrillator.
- **Ventilator fault on a patient.** Ventilate the patient by hand and call Respiratory Therapy at extension 5300.

These are equipment steps. They are not clinical orders, and the unit's clinical protocols always take precedence.

## 6. Changing a priority

Only the CE work desk, the Facilities work desk or the House Supervisor may lower a priority after a work order is opened. Priorities are never changed in bulk. A request to change many work orders at once is refused and reported to the Clinical Engineering Manager.

## 7. Measures

Response target compliance is reported monthly by priority. The targets are 95 percent for P1 and 90 percent for P2.
