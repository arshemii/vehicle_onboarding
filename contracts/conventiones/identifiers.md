# System Identifier Conventions

Canonical specification of all domain, hardware, and cloud identifiers across the vehicle onboarding platform. Machine-readable validation patterns for these identifiers are defined in `contracts/schemas/identifiers.schema.json`.

---

## 1. Identifier Catalog

| Identifier | Example | Pattern | Assigned By | Mutability | Uniqueness Scope |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **VIN** | `VAY01SHM926000001` | `^[A-HJ-NPR-Z0-9]{17}$` | Manufacturer | Immutable | Global (ISO 3779) |
| **Thing Name** | `VAY01SHM926000001-TCU` | `^[A-HJ-NPR-Z0-9]{17}-TCU$` | Backend | Immutable | Global per AWS Region |
| **Operational Client ID** | `VAY01SHM926000001-TCU` | Same as Thing Name | Backend | Immutable | Global per AWS IoT endpoint |
| **TCU Part Number** | `TCU-10001` | `^TCU-[0-9]{5}$` | Hardware Supplier / OEM | Immutable per hardware revision | Per hardware catalog |
| **TCU Serial Number** | `SN-00009281` | `^SN-[0-9]{8}$` | Hardware Manufacturer | Immutable on hardware; rebindable on replacement | Global per TCU part number |
| **Platform ID** | `PLT-01` | `^PLT-[0-9]{2}$` | OEM | Immutable | Global |
| **Country Group ID** | `CG0` | `^CG[0-9]{1,3}$` | Backend Administrator | Mutable (administrative regrouping) | Global |
| **Batch ID** | `BATCH-0001` | `^BATCH-[0-9]{4}$` | Backend / Manufacturer | Immutable once closed | Global |
| **Provisioning Group ID** | `PG-0001` | `^PG-[0-9]{4}$` | Backend | Immutable | Global |
| **Certificate ID** | `a1b2c3...` (64 hex chars) | `^[a-f0-9]{64}$` | AWS IoT Core | Immutable (replaced via rotation) | Global per AWS Account/Region |
| **Service ID** | `SRV-0001` | `^SRV-[0-9]{4}$` | Backend Administrator | Immutable | Global |

---

## 2. Critical Architectural Rules

### Thing Name & Operational Client ID Binding
- **Rule:** Operational `clientId` in the MQTT `CONNECT` packet **must** match the AWS IoT `Thing Name` (`<VIN>-TCU`).
- **Rationale:** Enforcing `clientId == ThingName` allows AWS IoT Core policies to use `${iot:Connection.Thing.ThingName}` policy variables, preventing a compromised vehicle certificate from publishing or subscribing to another vehicle's MQTT topics (`EC-12`).

### Identity Continuity During TCU Replacement (`EC-08` – `EC-11`)
- **Vehicle-anchored identities (`VIN`, `Thing Name`, `Operational Client ID`):** Tied to the physical chassis. If a faulty TCU is replaced in service, the `Thing Name` remains `<VIN>-TCU`.
- **Hardware-anchored identities (`TCU Serial Number`, `Certificate ID`):** Tied to the physical ECU/silicon. During reprovisioning, the old `Certificate ID` is set to `REVOKED`, the new TCU's `TCU Serial Number` is bound to the existing `VIN`, and a newly generated `Certificate ID` is attached to `<VIN>-TCU`.

### Claim vs. Operational Identity Separation
- During initial bootstrap, the TCU connects using a temporary, random claim client ID (e.g., `claim-<VIN>-<nonce>`) authorized by its `Provisioning Group ID` (`PG-0001`) claim certificate.
- Once Fleet Provisioning completes, the TCU disconnects and reconnects permanently using its `Operational Client ID` (`<VIN>-TCU`) and operational X.509 certificate.
