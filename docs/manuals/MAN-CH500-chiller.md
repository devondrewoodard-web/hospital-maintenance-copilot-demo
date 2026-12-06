# MAN-CH500: Kelvane CH-500 Water-Cooled Chiller, Service Manual

Document ID: MAN-CH500 · Revision G · Applies to: Kelvane CH-500 (site units CH-1 to CH-4) · Manufacturer: Kelvane Thermal

> **FICTIONAL DEMO DOCUMENT.** Kelvane Thermal, the CH-500 chiller, and every value, code and part number in this manual are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Safety

1.1 **Safety cutouts are never bypassed.** The low evaporator pressure cutout, the high condenser pressure cutout, the oil pressure switch and the chilled water flow switch protect the compressor and the evaporator tubes. Do not jumper, wedge or re-range any of them to keep a chiller running. A chiller run with low evaporator pressure can freeze and split its tubes.

1.2 **Lockout before opening anything** (POL-ENG-002). The chiller has electrical, refrigerant and water pressure energy.

1.3 **Refrigerant circuit work** is done only by Kelvane Service or a certified Facilities technician. This includes the electronic expansion valve and any charge adjustment.

1.4 **One reset rule.** After a safety trip, find the cause before restarting. If flow, pressures and temperatures are all normal and no cause is found, one reset is allowed, and the chiller is watched for 2 hours. A second trip on the same code within 24 hours means the chiller stays off until the cause is found.

## 2. Fault codes

| Code | Meaning | Most likely causes, in order |
|---|---|---|
| E-12 | Low oil pressure | Oil filter restricted; low oil level; oil pump fault |
| E-34 | Low evaporator pressure | Low chilled water flow (clogged evaporator strainer, pump problem, balancing valve partly closed); low refrigerant charge; expansion valve fault; fouled evaporator tubes |
| E-35 | High condenser pressure | Cooling tower fan not running; condenser water strainer clogged; low condenser water flow; fouled condenser tubes |
| E-60 | Loss of chilled water flow | Chilled water pump tripped; flow switch failed; closed valve |

## 3. Troubleshooting

### 3.1 E-34 low evaporator pressure

1. Do not reset yet. Read and record the evaporator and condenser pressures and the chilled water temperatures from the controller's trip log.
2. **Check chilled water flow first.** Read the evaporator water pressure drop across the inlet and outlet gauges. At design flow it is 9 to 12 psi. **A pressure drop below 6 psi means low flow.**
3. If flow is low, check in this order: the chilled water pump is running and its strainer is clear; the evaporator balancing valve is at its marked setting; the evaporator inlet strainer is clear. Clean the strainer if needed (section 4.1).
4. If flow is normal, the cause is on the refrigerant side. Check the sight glass and the superheat reading. Call Kelvane Service for a charge check and an expansion valve check.
5. Apply the one reset rule (section 1.4).

**Recurring E-34.** If the evaporator strainer needs cleaning more than twice in 12 months, cleaning it again is not the fix. Find where the debris is coming from: have the chilled water treatment and system filtration checked, and ask Kelvane Service to check the expansion valve actuator (part KV-5044) and the refrigerant charge.

### 3.2 E-35 high condenser pressure

1. Check that the cooling tower fan is running and its drive has not faulted.
2. Read the condenser water pressure drop. At design flow it is 7 to 10 psi. Below 5 psi means low flow: check the condenser water pump and clean the condenser water strainer.
3. If flow is normal and the approach temperature is more than 6 degrees F above the logged baseline, the condenser tubes are fouled. Schedule tube cleaning.

### 3.3 E-60 loss of chilled water flow

1. Check whether the chilled water pump has tripped. Reset the starter once and find out why it tripped.
2. If the pump is running and the pressure drop across the evaporator is normal, the flow switch has failed. Replace it, part KV-5061. Never jumper the flow switch to restart the chiller.

### 3.4 E-12 low oil pressure

1. Check the oil level in the sight glass with the compressor stopped.
2. Read the oil pressure differential. The minimum when running is 18 psi.
3. Replace the oil filter, part KV-5012, if the pressure drop across it is more than 12 psi.
4. If pressure is still low with a new filter and a correct oil level, call Kelvane Service.

## 4. Procedures

### 4.1 Cleaning the evaporator strainer

The strainer is the 8 inch basket strainer on the chilled water inlet. Screen: part KV-5030.

1. Tell the plant operator. Confirm the other chillers can carry the load.
2. Stop the chiller at the controller. Lock out the chiller disconnect and the chilled water pump for that chiller.
3. Close and lock the isolation valves on both sides of the strainer.
4. Open the strainer drain valve and bleed until the gauge reads zero.
5. Remove the 8 cover bolts and lift off the cover.
6. Lift out the screen. Clean it with a brush and water. Replace the screen if any mesh is torn or crushed.
7. Refit the screen and the cover with a new cover gasket. Tighten the 8 bolts in a star pattern to 75 ft-lb.
8. Close the drain. Open the inlet valve slowly and vent air at the high point. Open the outlet valve.
9. Remove locks. Start the pump and confirm the evaporator pressure drop is back to 9 to 12 psi.
10. Restart the chiller and record what was found in the screen on the work order.

### 4.2 Oil filter change

Lock out. Close the oil filter isolation valves. Relieve pressure at the service port. Replace the filter element, part KV-5012, and the housing O-ring. Open the valves, check for leaks, and confirm the oil pressure differential after restart.

## 5. Planned maintenance

Interval: every 3 months.

1. Record evaporator and condenser pressure drops, approach temperatures, oil pressure differential and compressor amps. Compare with the last four readings.
2. Check the oil level and look for oil or refrigerant leaks.
3. Inspect the starter and control panel for loose or discolored connections with power off.
4. Test the chilled water flow switch by closing the pump discharge valve slowly. The chiller must trip on E-60.
5. Inspect both strainers at the PM before the cooling season.
6. Replace the oil filter, part KV-5012, at every fourth PM (every 12 months).

## 6. Parts

| Part | Description | Stocked |
|---|---|---|
| KV-5012 | Oil filter | Central Plant storeroom |
| KV-5030 | Evaporator strainer screen, 8 inch | Central Plant storeroom |
| KV-5044 | Electronic expansion valve actuator | Kelvane Service only |
| KV-5061 | Chilled water flow switch | Central Plant storeroom |

## 7. Specifications

Capacity: 500 tons. Evaporator pressure drop at design flow: 9 to 12 psi. Condenser pressure drop at design flow: 7 to 10 psi. Minimum oil pressure differential: 18 psi. Strainer cover bolt torque: 75 ft-lb. Warranty: 5 years.
