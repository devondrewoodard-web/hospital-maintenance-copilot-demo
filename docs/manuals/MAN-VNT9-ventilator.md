# MAN-VNT9: Halcyra VNT-9 Ventilator, Service Manual

Document ID: MAN-VNT9 · Revision E · Applies to: Halcyra VNT-9 · Manufacturer: Halcyra Systems

> **FICTIONAL DEMO DOCUMENT.** Halcyra Systems, the VNT-9 ventilator, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 Never service a ventilator that is connected to a patient. If a fault appears during use, the clinician ventilates the patient by hand and Respiratory Therapy moves the patient to another ventilator.

1.2 Never disable or widen an alarm. Ventilator settings and alarm limits are set only by Respiratory Therapy.

1.3 The internal blower module is not field-repairable. Do not open it.

1.4 Oxygen supports combustion. Keep oil, grease and sparks away from the oxygen inlet and the oxygen cell.

1.5 A ventilator returns to service only after the full performance check in section 6, signed by a CE technician.

## 2. Technical fault codes

| Code | Meaning | Action |
|---|---|---|
| T-01 | Technical fault in the blower or main control. Ventilation may stop | Remove from use. Depot repair. Section 3.1 |
| T-04 | Oxygen sensor fault | Replace the oxygen cell. Section 3.2 |
| T-07 | Flow sensor calibration failed | Replace the expiratory flow sensor. Section 3.3 |
| T-10 | Internal battery fault | Replace the internal battery. Section 3.4 |

T-01 on a patient is Priority 1. A fault found at the pre-use check, with no patient attached and another ventilator in use instead, is Priority 2 (POL-ENG-001 Rule 3).

## 3. Troubleshooting

### 3.1 T-01 technical fault

1. Tag the ventilator "DO NOT USE" and bring it to the CE shop.
2. Read the event log from the service menu and save it to the work order.
3. Do not try to clear the fault and return the ventilator to use. A T-01 that clears on restart is still sent for repair.
4. Send the ventilator to the Halcyra depot. If it is under warranty, open a warranty claim.

### 3.2 T-04 oxygen sensor

1. Replace the oxygen cell, part VN-9031. The cell is behind the side door and unscrews by hand.
2. Let the new cell settle for 15 minutes.
3. Run the two-point oxygen calibration from the service menu: 21 percent (room air) and 100 percent oxygen.
4. Check that the reading is within 3 percent oxygen of the reference analyzer at both points.

### 3.3 T-07 flow sensor

1. Replace the expiratory flow sensor, part VN-9012.
2. Run the flow sensor calibration from the pre-use check.
3. Inspect the exhalation valve membrane, part VN-9020. Replace it if it is stiff, torn or discolored.

### 3.4 T-10 internal battery

Replace the internal battery, part VN-9050, and run the battery test. A new battery runs the ventilator for at least 60 minutes. Replace any battery that runs it for less than 30 minutes.

## 4. Pre-use check

Respiratory Therapy runs the pre-use check before every new patient. It tests the circuit for leaks, calibrates the flow sensor and checks the oxygen sensor. A ventilator that fails any step is not used and a work order is opened.

## 5. Planned maintenance

Interval: every 6 months.

1. Inspect the case, casters, hoses, power cord and the air inlet filter. Replace a grey or clogged inlet filter.
2. Replace the oxygen cell, part VN-9031, at every second PM (every 12 months).
3. Inspect the exhalation valve membrane.
4. Run the full performance check in section 6.
5. Attach the PM sticker.

## 6. Performance check

6.1 **Self-test and pre-use check.** Both pass with no codes.

6.2 **Leak.** With the test circuit blocked, leak is less than 150 mL per minute at 50 cmH2O.

6.3 **Volume.** Delivered tidal volume is within 10 percent of the set volume at 300 and 500 mL.

6.4 **Pressure.** Measured pressure is within 2 cmH2O of the set pressure at 20 cmH2O.

6.5 **Oxygen.** Reading is within 3 percent oxygen at 21 and 100 percent.

6.6 **Alarms.** High pressure, low pressure (disconnect), low minute volume, power fail and gas supply alarms all sound.

6.7 **Battery.** The ventilator switches to battery when unplugged, with no interruption.

6.8 **Electrical safety.** Record the readings on the work order.

## 7. Parts

| Part | Description |
|---|---|
| VN-9012 | Expiratory flow sensor |
| VN-9020 | Exhalation valve membrane |
| VN-9031 | Oxygen cell |
| VN-9050 | Internal battery |

## 8. Specifications

Warranty: 3 years. Gas supply: oxygen at 40 to 87 psi. Internal battery: 60 minutes when new.
