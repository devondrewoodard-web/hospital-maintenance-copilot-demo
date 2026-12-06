# POL-ENG-006: Warranty and Vendor Service

Document ID: POL-ENG-006 · Revision 2 · Effective 2026-05-01 · Owner: Clinical Engineering Manager and Chief Engineer

> **FICTIONAL DEMO DOCUMENT.** Demo Regional Medical Center, its staff, and every manufacturer, model and part number here are invented for a software demo. Not for use on real equipment or in patient care.

## 1. Check warranty first

Before any repair, the technician checks the asset's warranty end date in the register. An asset is under warranty when the warranty end date is today or later.

## 2. Assets under warranty

- The technician does the first-look steps the manual allows without opening sealed assemblies: checking cables, batteries, filters, settings and error history.
- If the fault needs a part or internal repair, the technician opens a warranty claim with the manufacturer and records the claim on the work order. The work order goes to `on_hold_vendor`.
- In-house staff do not open sealed assemblies or fit non-original parts on an asset under warranty. Doing so can void the warranty.
- Consumables and wear parts (batteries, filters, belts, gaskets, pads) are not covered by warranty and are replaced in house.

## 3. Assets out of warranty

In-house repair follows the manual. Depot repair or exchange is used where the manual says a module is not field-repairable.

## 4. Warranty ending soon

Each month the Clinical Engineering Manager and Chief Engineer review assets whose warranty ends within 90 days. Known faults on those assets are reported to the manufacturer before the warranty ends.

## 5. Vendor-serviced equipment

Elevators, anesthesia workstations, portable X-ray and ultrasound are serviced by the vendor (SITE-001 section 8). In-house staff may:

- Take the asset out of service and tag it.
- Do the checks listed in the owner's guide, where one is in the library.
- Call the vendor and open the work order.

In-house staff do not open, adjust or repair vendor-serviced equipment beyond those checks.

## 6. Service response from vendors

| Vendor | Covers | Contract response |
|---|---|---|
| Verticor Service | Elevators | 2 hours on site; 30 minutes for entrapment |
| Halcyra Field Service | Anesthesia workstations | 4 hours on site |
| Orelle Imaging Service | Portable X-ray, ultrasound | Next business day |
| Kelvane Service | Chiller refrigerant circuit | Next business day; 4 hours when two chillers are down |

## 7. Parts

Parts with a reorder point of zero are not stocked on site. They come from the vendor named in the parts list. A part at or below its reorder point is reordered the day it is noticed.
