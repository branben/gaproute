# GapRoute

A single-page app that uses NYC Open Data to show where New York City has a
surplus of emergency food and where it is short — and proposes the routes that
would close the gap.

Live: **https://branben.github.io/gaproute/**

## What it does

Pick any neighborhood with an emergency-food deficit. GapRoute finds the
nearby neighborhoods with surplus, allocates the pounds between them by
distance, and draws the routes on the city map. It shows how much of the
deficit those routes close, how many truckloads that takes, and how many miles
of driving it adds.

It also shows where the gap sits by borough, and how the city's net position
moved from a surplus in 2022 to a shortfall in 2025.

## Data

Two keyless NYC Open Data datasets:

| Dataset | ID | Used for |
|---|---|---|
| Emergency Food Supply Gap | `4kc9-zrs2` | Pounds needed vs supplied per neighborhood, 2022–2025 |
| 2020 Neighborhood Tabulation Areas | `9nt8-h7nd` | Neighborhood boundaries |

Supporting figures quoted in the page (DOHMH restaurant and school-cafeteria
inspection violations) come from `43nn-pn8j` and `5ery-qagt`.

**Read the sign correctly.** `supply_gap_lbs` is pounds *needed* minus pounds
*supplied*, so a positive number is a **deficit**. Reading it the other way
turns a citywide shortage into a surplus.

## The routing model

- Distances are straight-line between neighborhood centroids (haversine), not
  road distance.
- One straight truck carries 20,000 lb (~10 tons).
- Surplus neighborhoods are allocated nearest-first until the deficit is closed
  or the surplus runs out.

**This is what a router would propose. It is not a delivery plan.** The
underlying dataset is a citywide planning model, not observed deliveries — it
says where the modeled gap is, not where a truck went.

## What does not exist

The page also documents four datasets that were searched for and confirmed
absent from NYC Open Data: pantry hours and locations, storage and cold-chain
capacity, delivery manifests and handoff records, and any complaint type for
"could not get food." Those absences are why the coordination problem is
unmanaged.

## Build

```
python3 build.py      # template.html + geo.json + data.json -> index.html
```

`index.html` is self-contained (~210 KB) and needs no build step to serve.

## Caveats

- 65 of the city's 262 neighborhood tabulation areas have no row in the gap
  dataset and are drawn as "no data."
- Neighborhood centroids are area-weighted, so a label or route endpoint may
  fall slightly outside a concave neighborhood boundary.
- The page fetches live data in the browser; if the fetch fails it falls back
  to the embedded snapshot and says so in the footer.
