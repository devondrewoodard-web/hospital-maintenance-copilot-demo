# Demo Regional Medical Center: Site Profile

Document ID: SITE-001 · Revision 3 · Effective 2026-09-01 · Owner: Director of Facilities and Clinical Engineering

> **FICTIONAL DEMO DOCUMENT.** Demo Regional Medical Center, its staff, and every manufacturer, model and part number here are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Overview

Demo Regional Medical Center (DRMC) is a 300-bed acute care hospital on one campus with three buildings: the Main Tower, the Pavilion and the Central Plant. Two teams maintain the equipment:

- **Clinical Engineering (CE)** maintains medical devices. The CE shop is in the Main Tower basement.
- **Facilities** maintains building systems. Facilities works out of the Central Plant.

Both teams use one work order system and one asset register. Asset tags start with `DR-` followed by five digits, for example `DR-10367`. Work orders start with `WO-` followed by six digits.

## 2. Buildings and units

| Building | Floor | Units |
|---|---|---|
| Main Tower | B | Sterile Processing, Clinical Engineering shop |
| Main Tower | 1 | Emergency Department, Surgical Services (OR 1 to OR 10), PACU, Radiology, Security |
| Main Tower | 2 | ICU (24 beds), Respiratory Therapy |
| Main Tower | 3 | 3 Med-Surg (32 beds) |
| Main Tower | 4 | 4 Med-Surg (32 beds) |
| Main Tower | 5 | 5 Med-Surg (32 beds) |
| Main Tower | 6 | 6 Oncology |
| Pavilion | 2 | Labor & Delivery (L&D OR 1 and L&D OR 2) |
| Pavilion | 3 | NICU |
| Central Plant | 1 | Chiller room, boiler room, generator room, fire pump room, Engineering office |

## 3. Room numbering

Patient rooms in the Main Tower use the floor number followed by a two-digit room number. Room 412 is room 12 on floor 4, which is 4 Med-Surg. Room 207 is in the ICU.

- ICU: rooms 201 to 224
- 3 Med-Surg: rooms 301 to 332
- 4 Med-Surg: rooms 401 to 432
- 5 Med-Surg: rooms 501 to 532

Each of these rooms has one bedside monitor fixed to the wall, and the monitor's asset name includes the room number. Rooms on 6 Oncology, Labor & Delivery and the NICU do not have a monitor in this asset register, so a report of a bedside monitor problem from one of those units needs a person to confirm the device.

## 4. Fixed and mobile equipment

**Fixed to a location.** Bedside monitors, anesthesia workstations (one per OR), sterilizers, ultrasound rooms, medical gas alarm panels, and all plant equipment. These can be found by room or by short name (for example `CH-3`, `AHU-7`, `EL-5`, `SV-2`, `GEN-2`).

**Mobile, assigned to a home unit.** Infusion pumps, ventilators, defibrillators (one per crash cart) and portable X-ray units. A mobile device can only be identified for certain by the asset tag on the device. If a caller cannot read the tag, the work order is opened against the unit and CE identifies the device on arrival.

## 5. Spare pools

A failure of a pooled device is covered by swapping in a spare. The failed device is tagged and sent to CE. The hospital does not lose the function while the device is repaired.

| Device | Spare pool | Where |
|---|---|---|
| Infusion pumps (IP-200, IP-150) | Each unit keeps clean spares | Unit clean equipment room |
| Defibrillators (DX-3) | 3 spares | CE shop (`Spare 1` to `Spare 3`) |
| Ventilators (VNT-9) | 4 units | Respiratory Therapy equipment room |

There is no spare for a bedside monitor, an anesthesia workstation, a sterilizer, an elevator or any plant asset.

## 6. Air handling units

| Unit | Serves | Building |
|---|---|---|
| AHU-1 | Main lobby and administration | Main Tower |
| AHU-2 | Radiology | Main Tower |
| AHU-3 | Emergency Department | Main Tower |
| AHU-4 | Lab and pharmacy | Main Tower |
| AHU-5 | 3 Med-Surg | Main Tower |
| AHU-6 | 4 Med-Surg | Main Tower |
| AHU-7 | OR suite (Surgical Services) | Main Tower |
| AHU-8 | ICU | Main Tower |
| AHU-9 | 5 Med-Surg | Main Tower |
| AHU-10 | 6 Oncology | Main Tower |
| AHU-11 | Sterile Processing and basement | Main Tower |
| AHU-12 | Labor & Delivery | Pavilion |
| AHU-13 | NICU | Pavilion |
| AHU-14 | Pavilion lobby and clinics | Pavilion |
| AHU-15 | Kitchen and dining | Main Tower |
| AHU-16 | Central Plant offices | Central Plant |

AHU-7 and AHU-8 serve critical care areas. A supply fan failure, freeze stat trip or high discharge air temperature on either unit is a Priority 1 event (see POL-ENG-001).

## 7. Central plant

| System | Assets | Redundancy |
|---|---|---|
| Chilled water | CH-1, CH-2, CH-3, CH-4 (Kelvane CH-500) | Peak summer load needs three chillers. One chiller can be down in summer; two can be down in winter. |
| Steam | BLR-1, BLR-2, BLR-3 | Two boilers carry the winter load. |
| Emergency power | GEN-1, GEN-2, GEN-3 (Ostrand GN-750), ATS-1 to ATS-6 | Two generators carry the essential load. With one generator out of service there is no reserve. |
| Fire protection | FP-1 | No redundancy. |
| Vertical transport | EL-1 to EL-4 passenger, EL-5 and EL-6 bed elevators (Main Tower); EL-7 passenger and EL-8 bed elevator (Pavilion) | EL-5 and EL-6 are the only bed elevators in the Main Tower. |

Automatic transfer switches by branch: ATS-1 Life Safety, ATS-2 Critical, ATS-3 Equipment (Main Tower); ATS-4 Life Safety, ATS-5 Critical, ATS-6 Equipment (Pavilion).

## 8. Who services what

| Serviced by | Equipment |
|---|---|
| CE, in house | Infusion pumps, bedside monitors, defibrillators, ventilators, sterilizers |
| Facilities, in house | Chillers, air handlers, boilers, generators, transfer switches, medical gas alarm panels, fire pump |
| Verticor Service (vendor) | All elevators |
| Halcyra Field Service (vendor) | Anesthesia workstations; depot repair of defibrillators and ventilators |
| Orelle Imaging Service (vendor) | Portable X-ray and ultrasound |
| Kelvane Service (vendor) | Chiller refrigerant circuit work and expansion valves |

The manual library does not hold service manuals for vendor-serviced anesthesia workstations (AX-5), portable X-ray (RX-2) or ultrasound (US-4), or for the boilers (BL-60) and the fire pump (FP-1500). Questions about servicing those go to the vendor or to the Chief Engineer.
