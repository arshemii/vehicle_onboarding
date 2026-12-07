# System Identifiers Convention

This schema (`identifiers.schema.json`) defines the standard ID formats used across all services, hardware modules, and AWS IoT Core. Other schemas reference these rules instead of repeating regex patterns.

## Identifier Rules

| Name | Format / Pattern | Example | Assigned By | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `Vin` | `^[A-HJ-NPR-Z0-9]{17}$` | `VAY01SHM926000001` | Manufacturer | 17 uppercase letters and numbers (ISO 3779). Letters `I`, `O`, and `Q` are not allowed. |
| `ThingName` | `^[A-HJ-NPR-Z0-9]{17}-TCU$` | `VAY01SHM926000001-TCU` | Backend | Vehicle VIN followed by `-TCU`. Used as the AWS IoT Core Thing Name. |
| `OperationalClientId` | Same as `ThingName` | `VAY01SHM926000001-TCU` | Backend | MQTT Client ID for normal vehicle connections. Must match `ThingName` for AWS IoT policy checks. |
| `TcuPartNumber` | `^TCU-(BASE\|MID\|HIGH)-[0-9]{5}$` | `TCU-BASE-10001` | Hardware Supplier / OEM | Shows the TCU hardware tier (`BASE`, `MID`, or `HIGH`) and a 5-digit part code. |
| `TcuSerialNumber` | `^SN-[0-9]{8}$` | `SN-00009281` | Hardware Manufacturer | Physical serial number flashed on the TCU (`SN-` + 8 digits). |
| `PlatformId` | `MonoMotive`, `AuraMotive`, `VegaMotive` | `MonoMotive` | OEM | Fixed list of supported vehicle architectures. |
| `CountryGroupId` | `CG0` to `CG4` | `CG3` | Backend Admin | Reuses `market` from `vehicle-taxonomy.schema.json`. |
| `BatchId` | `^BATCH-[0-9]{6}$` | `BATCH-000001` | Backend / Manufacturer | Reuses `manufacturing_batch` from `vehicle-taxonomy.schema.json`. |
| `ProvisioningGroupId` | `^PG-[0-9]{6}$` | `PG-000001` | Backend | Reuses `provisioning_group` from `vehicle-taxonomy.schema.json`. |
| `CertificateId` | `^[a-f0-9]{64}$` | `e3b0c442...52b855` | AWS IoT Core | 64-character lowercase hex ID of the X.509 certificate. |
