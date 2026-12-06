# POL-ENG-004: Planned Maintenance Program

Document ID: POL-ENG-004 · Revision 5 · Effective 2026-02-01 · Owner: Clinical Engineering Manager and Chief Engineer

> **FICTIONAL DEMO DOCUMENT.** Demo Regional Medical Center, its staff, and every manufacturer, model and part number here are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Purpose

Every asset in the register has a planned maintenance (PM) interval. PMs are done on time, to the manufacturer's procedure, and recorded.

## 2. Intervals

| Equipment | Interval |
|---|---|
| Emergency generators, transfer switches, elevators, fire pump | Monthly |
| Chillers, air handlers, boilers, sterilizers, medical gas alarm panels | Every 3 months |
| Ventilators, defibrillators, anesthesia workstations | Every 6 months |
| Infusion pumps, bedside monitors, portable X-ray, ultrasound | Every 12 months |

Generator and transfer switch load tests run on the first Tuesday of each month at 06:00.

## 3. On time

A PM is on time when it is completed in or before the calendar month it is due. A PM not completed by the end of its due month is overdue.

## 4. Targets

| Risk class | On-time target |
|---|---|
| Life support | 100 percent |
| High | 100 percent |
| Medium | 95 percent |

## 5. When a PM cannot be done

- **Device cannot be found.** Mobile devices are searched for on the home unit and neighboring units. After two attempts the unit manager is asked to find it. The PM stays open.
- **Device in use on a patient.** The PM is rescheduled inside the due month. A life-support device is never taken off a patient for a PM.
- **Overdue life-support or high-risk asset.** The Clinical Engineering Manager or Chief Engineer is told on the first day it is overdue, and decides whether the asset stays in service.

## 6. A failed PM

A PM that finds a fault is recorded with the result `fail`, and a corrective work order is opened against the asset the same day. The corrective work order takes its priority from POL-ENG-001.

## 7. Scheduled parts

Some parts are changed on a schedule during the PM whether or not they have failed:

| Model | Part | How often |
|---|---|---|
| VNT-9 ventilator | Oxygen cell VN-9031 | Every second PM (12 months) |
| CH-500 chiller | Oil filter KV-5012 | Every fourth PM (12 months) |
| AH-20 air handler | Prefilters KV-F08 | Every PM (3 months) |
| SV-400 sterilizer | Door gasket SQ-4012 | Every fourth PM (12 months) |
| GN-750 generator | Fuel filter GN-F750 and oil filter GN-OF750 | Every twelfth PM (12 months) |

## 8. Reporting

PM compliance is reported monthly by department and risk class. Repeat failures (the same fault on the same asset more than once in 12 months) are reviewed each quarter to decide whether the PM procedure, the interval or the asset itself needs to change.
