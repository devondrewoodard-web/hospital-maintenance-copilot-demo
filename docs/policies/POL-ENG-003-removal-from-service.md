# POL-ENG-003: Removing Equipment from Service and Equipment Incidents

Document ID: POL-ENG-003 · Revision 3 · Effective 2026-01-15 · Owner: Clinical Engineering Manager · Reviewed by: Patient Safety Officer

> **FICTIONAL DEMO DOCUMENT.** Demo Regional Medical Center, its staff, and every manufacturer, model and part number here are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Purpose

Equipment that is not safe to use is taken out of use at once, marked so nobody uses it by mistake, and returned only after it is tested.

## 2. Taking a device out of service

1. Stop using the device. Move the patient to another device if one is in use.
2. Attach a red "DO NOT USE" tag with the date, the unit, the alarm or fault code, and the name of the person who tagged it.
3. Open a work order. Give the asset tag if it can be read.
4. Put the device in the unit's soiled or repair holding area. Do not return it to the clean equipment room.

The asset status is set to `out_of_service` in the register while a clinical device has an open corrective work order.

## 3. Returning a device to service

Only CE (medical devices) or Facilities (building systems) returns equipment to service. The technician completes the manual's performance check and records the result on the work order. A device that fails any step of the performance check stays out of service.

## 4. Equipment involved in patient harm

When a patient was harmed, or might have been harmed, and equipment may have played a part:

1. Care for the patient first.
2. **Sequester the device.** Leave it exactly as it was. Do not clean it, change settings, clear the alarm history, or unplug accessories. Keep every disposable that was attached, including administration sets and electrodes.
3. Tag it "DO NOT USE: INCIDENT. DO NOT REPAIR."
4. Call Risk Management at extension 5400 (the House Supervisor at 5000 after hours) and Engineering dispatch at 5111.
5. Open a P1 work order (POL-ENG-001 Rule 1) that says "incident, device sequestered".

CE does not test, repair or download from a sequestered device until Risk Management releases it. The maintenance copilot does not troubleshoot a device in this state. It opens the P1 work order and hands off to Risk Management.

## 5. Recalls and service bulletins

A manufacturer's recall or service bulletin is logged by the Clinical Engineering Manager, who decides which assets are affected and opens work orders for them. Service bulletin SB-150-09 for the Corvane IP-150 infusion pump is the current open bulletin (see MAN-IP200 Appendix B).

## 6. Disposal

A device beyond economical repair is retired by the Clinical Engineering Manager. Patient data is removed before the device leaves the hospital.
