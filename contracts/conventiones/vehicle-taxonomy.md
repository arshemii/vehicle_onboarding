# Vehicle Taxonomy Convention

This schema (`vehicle-taxonomy.schema.json`) defines the 10 standard fields that describe a vehicle in the onboarding system.

## General Rules

- All 10 fields are required.
- Extra fields are not allowed (`additionalProperties: false`).
- `platform` and `vin` use the shared definitions from `identifiers.schema.json`.

## Fields

| Field | Type / Rule | Example | Description |
| :--- | :--- | :--- | :--- |
| `brand` | String | `Vayu` | Commercial brand name of the manufacturer. |
| `model` | String | `Shemiran` | Commercial model name of the vehicle. |
| `platform` | `MonoMotive`, `AuraMotive`, or `VegaMotive` | `MonoMotive` | Technical vehicle architecture (from `identifiers.schema.json`). |
| `variant` | `^[1-9][0-9]{1,3} HP$` \vert{} `141 HP` \vert{} Engine or motor power (2 to 4 digits, no leading zero, followed by a space and `HP`). \vert{} \vert{} `market` \vert{} `CG0`, `CG1`, `CG2`, `CG3`, `CG4` \vert{} `CG3` \vert{} Target sales market by country group. Country mappings are documented separately. \vert{} \vert{} `production_period` \vert{} `^[0-9]{4} Q[1-4]$` | `2026 Q3` | Manufacturing year and quarter, separated by a space. |
| `vehicle_cohort` | `^[A-Za-z0-9]+-CG[0-4]-[0-9]{4}Q[1-4]$` \vert{} `Shemiran-CG4-2026Q3` \vert{} Groups vehicles with the same `<Model>-<Market>-<Quarter>` (no space before `Q`). \vert{} \vert{} `manufacturing_batch` \vert{} `^BATCH-[0-9]{6}$` | `BATCH-000001` | Manufacturing or registration lot ID (`BATCH-` + 6 digits). |
| `provisioning_group` | `^PG-[0-9]{6}$` \vert{} `PG-000001` \vert{} Group of vehicles allowed to use the same factory claim credentials (`PG-` + 6 digits). \vert{} \vert{} `vin` \vert{} `^[A-HJ-NPR-Z0-9]{17}$` | `VAY01SHM926000001` | 17-character ISO 3779 VIN (from `identifiers.schema.json`). |
