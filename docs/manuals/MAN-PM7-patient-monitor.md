# MAN-PM7: Lumetra PM-7 Bedside Monitor, Service Manual

Document ID: MAN-PM7 · Revision C · Applies to: Lumetra PM-7 · Manufacturer: Lumetra Monitoring

> **FICTIONAL DEMO DOCUMENT.** Lumetra Monitoring, the PM-7 monitor, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 Tell the nurse before you touch a monitor that has a patient attached. Do not silence or pause alarms yourself.

1.2 Do not open the monitor case while a patient is attached. If the repair needs the case open, the nurse moves the patient to another monitored bed first.

1.3 Disconnect AC power and remove the battery before opening the case. Wait 60 seconds for the power supply to discharge.

1.4 Never change alarm limits or alarm volume as part of a repair. Alarm settings belong to the clinical staff.

1.5 After any repair that opens the case, run the electrical safety test in section 6.4.

## 2. Fault codes

| Code | Meaning | Most likely causes, in order |
|---|---|---|
| C-02 | Network disconnected. The bed is not shown at the central station | Patch cable unplugged at the wall jack or the monitor; damaged patch cable; network module failed; wall jack or network switch fault |
| N-04 | NIBP cuff leak | Cuff or connector leak; NIBP hose cracked |
| N-07 | NIBP pump fault | NIBP pump assembly failed |
| H-11 | Fan failure | Cooling fan seized or blocked |
| E-50 | Display fault. The screen is black and the monitor still alarms | Display assembly failed; display cable loose |
| E-52 | Power supply fault | Power supply failed |

## 3. Troubleshooting

### 3.1 C-02 network disconnected

During C-02 the monitor keeps measuring and its bedside alarms still sound. Only the link to the central station is lost. The nurse keeps the patient under direct observation or moves the patient to a monitored bed until the link is back (POL-ENG-001 section 5).

1. Check the patch cable at both ends: the wall jack and the network port on the rear of the monitor. A cable knocked out when a bed is moved is the most common cause. Push it in until it clicks.
2. Look at the link light beside the network port. Green means the link is up. Off means no link.
3. If the light is off, replace the patch cable with a known-good cable.
4. If the light is still off, connect the monitor to a wall jack that is known to work, for example the jack of a neighboring bed that is on the central station.
5. If the light is off on a known-good jack, the network module has failed. Replace it (section 4.1), part LM-7020.
6. If the light comes on at a known-good jack, the fault is in the original wall jack or the network switch. Tell the CE work desk, which brings in the network team.
7. Confirm with the nurse that the bed shows at the central station with the right bed label. It should appear within 60 seconds.

### 3.2 N-04 cuff leak and N-07 pump fault

1. For N-04, fit a new cuff. If the message stays, replace the NIBP hose, part LM-7045, and run the leak test in section 6.2.
2. For N-07, replace the NIBP pump assembly, part LM-7040, and run both NIBP tests in section 6.2.

### 3.3 H-11 fan failure

Check the rear vents for lint or a blanket blocking them. If the fan does not spin at power-on, replace the cooling fan, part LM-7088. The monitor shuts itself down when its internal temperature reaches 65 degrees C, so do not leave an H-11 for later.

### 3.4 E-50 display fault

The monitor is still measuring and alarming but nothing can be read. Open the case (section 1.3), reseat the display cable, and power on. If the screen stays black, replace the display assembly, part LM-7110.

### 3.5 E-52 power supply fault

Replace the power supply, part LM-7100. Run the electrical safety test in section 6.4.

## 4. Replacement procedures

### 4.1 Network module, part LM-7020

The network module can be changed with the case closed.

1. Power the monitor off.
2. Remove the two T10 screws on the module's rear cover plate.
3. Pull the module straight out by its tab.
4. Slide the new module in until it seats. Refit the two screws and tighten to 0.6 N·m.
5. Power on. Reconnect the patch cable and check for a green link light.
6. Do step 7 of section 3.1.

### 4.2 Parts inside the case

Follow section 1.3 first. The fan, display, power supply and NIBP pump each unplug from the main board with one connector. Keep the case screws in order. They are two lengths.

## 5. Planned maintenance

Interval: every 12 months.

1. Inspect the case, mount, cables, patient leads and hoses.
2. Clean the vents and the fan intake.
3. Run the performance check in section 6.
4. Confirm the bed label at the central station matches the room.
5. Attach the PM sticker.

## 6. Performance check

6.1 **Self-test.** Power on. No codes.

6.2 **NIBP.** Static pressure accuracy: readings within 3 mmHg of the reference gauge at 50, 150 and 250 mmHg. Leak test: pressure drop of less than 6 mmHg in 60 seconds from 250 mmHg.

6.3 **ECG and SpO2.** With the simulator, heart rate reads within 2 beats per minute at 60 and 120. SpO2 reads within 2 percent at 97 percent.

6.4 **Electrical safety.** Record ground resistance and leakage current on the work order. The monitor fails if ground resistance is above 0.2 ohm.

6.5 **Alarms.** A high heart rate on the simulator sounds the bedside alarm and shows at the central station.

## 7. Parts

| Part | Description |
|---|---|
| LM-7020 | Network module |
| LM-7040 | NIBP pump assembly |
| LM-7045 | NIBP hose |
| LM-7088 | Cooling fan |
| LM-7100 | Power supply |
| LM-7110 | Display assembly |

## 8. Specifications

Warranty: 3 years. Operating temperature: 10 to 35 degrees C. Network: one wired port. The PM-7 has no wireless link.
