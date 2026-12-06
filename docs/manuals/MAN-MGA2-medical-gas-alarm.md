# MAN-MGA2: Aerivo MGA-2 Medical Gas Alarm Panel, Service Manual

Document ID: MAN-MGA2 · Revision B · Applies to: Aerivo MGA-2 area and master alarm panels · Manufacturer: Aerivo Gas Systems

> **FICTIONAL DEMO DOCUMENT.** Aerivo Gas Systems, the MGA-2 panel, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **A medical gas alarm is treated as real until line pressure is proven normal.** Never assume the panel is wrong.

1.2 **An alarm panel is never disabled.** Do not disconnect the buzzer, pull the sensor plug, or leave a panel powered down to stop an alarm. The Silence button mutes the buzzer only. The light stays on until the condition clears, and the buzzer sounds again after 10 minutes if it has not.

1.3 Zone valves are closed only on the order of the charge nurse and Respiratory Therapy together. Closing a zone valve cuts off gas to patients.

1.4 Sensor modules are specific to one gas and are keyed so they fit only the correct port. Never force a module and never swap modules between gases.

## 2. Normal readings and alarm points

| Gas | Normal | Low alarm | High alarm |
|---|---|---|---|
| Oxygen | 50 to 55 psi | 40 psi | 60 psi |
| Medical air | 50 to 55 psi | 40 psi | 60 psi |
| Nitrous oxide | 50 to 55 psi | 40 psi | 60 psi |
| Medical vacuum | 15 to 22 inHg | 12 inHg | none |

## 3. Panel messages

| Message | Meaning | Priority |
|---|---|---|
| O2 LOW, AIR LOW, N2O LOW, VAC LOW | Line pressure or vacuum is at or below the low alarm point | P1 |
| O2 HIGH, AIR HIGH, N2O HIGH | Line pressure is at or above the high alarm point | P1 |
| SENSOR FAULT | The panel has lost the signal from a sensor module | P2 |
| POWER FAIL | The panel is dark or running on its internal backup | P2 |

## 4. Troubleshooting

### 4.1 Low or high pressure alarm

1. Call Respiratory Therapy at extension 5300. They check patients on oxygen.
2. Connect a calibrated test gauge at the zone valve box test port for the area and read the line pressure.
3. If the pressure is outside the normal range, the alarm is real. Tell the Central Plant and follow POL-ENG-005 section 4. Portable cylinders are brought to the unit if pressure is not confirmed normal within 10 minutes.
4. If the test gauge reads normal and the panel does not, the sensor is wrong. Go to section 4.2.
5. A short low alarm during a bulk oxygen tank changeover is recorded and reviewed with the gas supplier.

### 4.2 SENSOR FAULT

1. Verify the actual line pressure with the test gauge first (section 4.1 step 2). The area has no working alarm for that gas until the sensor is fixed.
2. Check the sensor cable at the module and at the panel.
3. Replace the sensor module. Pressure gases: part MG-2205. Vacuum: part MG-2210. The module sits behind a self-sealing check valve, so the line stays pressurized while the module is changed.
4. Test the new module (section 5).

### 4.3 POWER FAIL

The panel is fed from the life safety branch of emergency power. Check the breaker. If the breaker is closed and the panel is dark, replace the panel power supply, part MG-2240, and test every signal (section 5).

## 5. Test after repair and at each PM

1. Press and hold Test. Every light and the buzzer must work.
2. For each gas, connect the test set to the module's test port and lower the pressure slowly. The low alarm must trigger at 40 psi, within 2 psi.
3. Raise the pressure. The high alarm must trigger at 60 psi, within 2 psi.
4. For vacuum, the low alarm must trigger at 12 inHg, within 1 inHg.
5. Confirm each alarm also shows at both master panels: the Engineering office and the Security desk.
6. Record the trigger points on the work order.

## 6. Planned maintenance

Interval: every 3 months. Run the test in section 5 on every gas, inspect the cables and the panel face, and check that the panel label shows the rooms it covers.

## 7. Parts

| Part | Description |
|---|---|
| MG-2205 | Pressure sensor module |
| MG-2210 | Vacuum sensor module |
| MG-2240 | Panel power supply |

## 8. Specifications

Alarm accuracy: within 2 psi for pressure and 1 inHg for vacuum. Silence period: 10 minutes. Power: life safety branch, with a 15 minute internal backup. Warranty: 2 years.
