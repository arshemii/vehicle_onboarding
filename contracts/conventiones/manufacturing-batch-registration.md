# Manufacturing Batch Registration Convention

This schema (`manufacturing-batch-registration.schema.json`) defines the input payload sent when registering a new manufacturing batch of vehicles.

## General Rules

- All 7 fields are required.
- Extra fields are not allowed (`additionalProperties: false`).
- Most field formats are reused directly from `vehicle-taxonomy.schema.json` and `identifiers.schema.json`.
- `brand`, `model`, and `variant` must be between 1 and 64 characters long.

## Fields

| Field | Format / Rule | Example | Notes |
| :--- | :--- | :--- | :--- |
| `brand` | String (1–64 chars) | `Vayu` | Manufacturer brand name. |
| `model` | String (1–64 chars) | `Shemiran` | Vehicle model name. |
| `platform` | `MonoMotive`, `AuraMotive`, `VegaMotive` | `AuraMotive` | Vehicle architecture from `identifiers.schema.json`. |
| `variant` | `^[1-9][0-9]{1,3} HP$` (1–64 chars) | `141 HP` | Power rating from `vehicle-taxonomy.schema.json`. |
| `market` | `CG0` to `CG4` | `CG2` | Country group code from `vehicle-taxonomy.schema.json`. |
| `production_period` | `^[0-9]{4} Q[1-4]$` | `2026 Q3` | Manufacturing quarter from `vehicle-taxonomy.schema.json`. |
| `vins` | Array of `Vin` (1 to 30 items) | `["VAY01SHM926000001"]` | List of 17-char VINs in this batch. All VINs in the array must be unique. |

## Example Payload

```json
{
  "brand": "Vayu",
  "model": "Shemiran",
  "platform": "AuraMotive",
  "variant": "141 HP",
  "market": "CG2",
  "production_period": "2026 Q3",
  "vins": [
    "VAY01SHM926000001",
    "VAY01SHM926000002",
    "VAY01SHM926000003"
  ]
}
```
