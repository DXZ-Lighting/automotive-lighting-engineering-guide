# Lighting project worksheets

Use the CSV links below to preview each sheet on GitHub. Choose **Download raw file** to save a working copy. Keep completed forms and customer records in your own project files.

## Light bar current

The [current table](../data/published-current.csv) lists 32 published readings for 29 models. Filter by model and retain voltage and method. The first 31 rows preserve records with a populated current field from the [December measurement table](../data/public-light-measurements-2026-12-19/photometric-records.csv). The extra 20C01 row comes from the [light bar harness guide](https://dxzchina.com/led-light-bar-wiring-harness-relay-guide/). Where another guide supplied the current, the source link points there. Blank fields mean unavailable.

| Bar | Test voltage | Current | Input power |
| --- | ---: | ---: | ---: |
| 20C01 | 13.2 V | 11.31 A | 149.3 W |
| 20C02 | 13.2 V | 12.42 A | 164.0 W |

For a worked scenario, choose **Direct current** in the [voltage drop calculator](https://dxzchina.com/resources/led-throw-distance-and-voltage-drop-calculator/#eng-vd). At 13.2 V and 12.42 A, a 3 m one-way run of 4 mm² copper at 20 °C gives 0.02586 Ω for the pair and about 0.321 V drop. This holds current constant and excludes contact losses. The readings do not establish startup current, ampacity or fuse selection. Keep the 20C01 bench reading separate from LAB-03 and LAB-08, which used other test conditions.

## OEM and ODM

1. Use the [supplier verification checklist](supplier-verification.csv) to match the site, revision and evidence to the proposed supplier. Record gaps and name an owner before closing each review.
2. Copy the [sample acceptance form](sample-acceptance.csv) for each sample and operating mode. Agree limits, units, fixtures and warm-up conditions before testing. Enter readings and evidence references. Mark each result Pass, Fail, Pending or N/A with a reason.
3. Record the reviewer, date, disposition and approval reference on the final row. Leave unresolved samples on hold. A completed worksheet still needs the approval process agreed for the [OEM/ODM project](https://dxzchina.com/oem-odm/).

## Excavator lighting by zone

Start with the [excavator zone worksheet](excavator-zones.csv) and the [position guide](https://dxzchina.com/excavator-lights/). Use separate areas for the bucket, loading face and rear clearance. The [input records](../data/public-light-measurements-2026-12-19/photometric-records-blog.csv) describe individual lamps under 13.2 V class test conditions.

| Trial location | Input to compare | Check on the machine |
| --- | --- | --- |
| Boom, bucket edge | H-37F-16 flood, 1,317 lm, 19.8 W (BLOG-01) | Look for bucket shadow at different boom positions. |
| Cab front, loading face | H-F-128 combo, 2,398 lm, 28.5 W (BLOG-05) | Compare central and edge readings and check cab reflections. |
| Counterweight | Select a separate rear lamp after measuring the rear area. | Record obstruction and glare from adjacent viewpoints. |

Example only. For a 6 × 4 m area, an assumed 50 lx average and 0.60 utilisation, the [excavator calculator](https://dxzchina.com/resources/led-throw-distance-and-voltage-drop-calculator/#eng-exc) gives ceil(50 × 24 / (1,317 × 0.60)) = 2 lamps. This totals 39.6 W, or 3.0 A at 13.2 V under the same input assumptions. The average cannot predict dark spots. Record the installed grid minimum and average separately. Verify the machine supply and actual lamp input before reusing a value on a 24 V system.

## Forklift warning projection

Use the [projection trial log](forklift-projection-log.csv) with the [floor visibility checklist](forklift-light-checklist.md) and [spot and line guide](https://dxzchina.com/blue-spot-vs-red-zone-forklift-lights/).

On a level floor, a ray from height h aimed downward at angle θ **from horizontal** intersects the floor at horizontal distance h / tan(θ) from the point under the lens. Use 0° < θ < 90°. To compare with a truck edge in the same vertical plane, add the signed offset of that point from the edge, positive outwards.

| Example height | Downward angle | Calculated distance from lens floor point |
| ---: | ---: | ---: |
| 2.0 m | 30° | 3.46 m |
| 2.0 m | 45° | 2.00 m |
| 2.0 m | 60° | 1.15 m |

These geometry examples set no clearance or safety threshold. A shaped line or arc can extend well away from its axis. For an approved stationary trial, identify the truck edge and record near, centre and far positions from that edge. Repeat for each load state and floor surface. Record ambient and lamp-on readings at the same point, viewing position, glare, obstructions and photo ID. For an arc, repeat at the centre and both ends. Apply site-specific review criteria. No completed DXZ floor trial is included.
