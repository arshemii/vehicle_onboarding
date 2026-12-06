# decision_v1 — Vehicle Onboarding Platform

Baseline: 2026-12-05 | Living architectural decision register | Repository: `arshemii/vehicle_onboarding`, `dev-ph1`.

Status labels: **Agreed** = stated or accepted by project owner; **Proposed** = recommendation awaiting acceptance; **Open** = unresolved design question. The register is a design baseline, not a verified implementation.

## Scope and deployment

| ID | Status | Decision |
|---|---|---|
| D001 | Agreed | Vehicle onboarding control plane: registration, credentials, lifecycle, recovery, entitlement configuration and enforcement interface, monitoring and audit. Telemetry ingestion and implementation of connected services are excluded. |
| D002 | Agreed | GitHub showcase, ready to deploy on AWS, with local development/testing; no live deployment planned. |
| D003 | Agreed | Design target: 500,000 vehicles, one European AWS region. No multi-region deployment required for V1. |
| D004 | Proposed | AWS SAM/CloudFormation for reproducible infrastructure, local adapters/emulators and automated tests; managed services retain native multi-AZ behavior. |
| D005 | Agreed | One TCU per vehicle is responsible for remote communication. |
| D006 | Agreed | Secure manufacturing credential installation and physical HSM implementation are outside scope, but their interfaces and security requirements are in scope. |

## Taxonomy and manufacturing

| ID | Status | Decision |
|---|---|---|
| D007 | Agreed | Distinguish brand, model, platform, variant, country, production quarter, vehicle cohort, manufacturing batch, provisioning group and VIN. |
| D008 | Proposed | Provisioning groups are independent security domains, not inherently bound to platform, country or batch. Multiple eligible batches may share claim credentials. |
| D009 | Proposed | Group assignment limited to a registration quarter; provisioning deadline one year after quarter end as an initial example. Separate policy deadlines from X.509 validity. Configure limits and deadlines; no indefinite reuse. |
| D010 | Proposed | Group lifecycle OPEN (new assignments and provisioning), CLOSED (existing enrollments only), RETIRED (neither). Revoke on permanent closure/deadline/compromise; handle pending enrollment exceptions explicitly. |
| D011 | Agreed | Administrator registers batch; backend finds or creates claim group, registers VINs as PENDING and makes credential package available for secure manufacturing handoff. |
| D012 | Proposed | Private claim credential package in restricted encrypted S3 with audited, short-lived access; group metadata in DynamoDB. Never commit actual secrets. |
| D013 | Proposed | VIN supplied by OEM, validated and immutable; no production VIN generation by backend. Thing Name and operational MQTT Client ID equal `<VIN>-TCU`; temporary claim client ID separate. Hardware part number identifies design; serial number identifies physical unit in supplier namespace. Certificate ID assigned by AWS. |

## Provisioning and credential security

| ID | Status | Decision |
|---|---|---|
| D014 | Agreed | Unique high-entropy enrollment token per VIN; store SHA-256 hash in backend. |
| D015 | Proposed | Use 256 random bits, constant-time hash comparison, expiration and conditional reservation bound to certificate/attempt, single use upon completion with controlled recovery. Validate VIN, lifecycle, claim group, token, deadline and conflicts. Never log tokens. |
| D016 | Agreed | CSR-based operational certificate issuance. Operational private key generated and retained on TCU; non-exportable hardware-backed key is a requirement. |
| D017 | Proposed | Fleet Provisioning by claim: mTLS using claim, create certificate from CSR, RegisterThing with pre-provisioning hook, reconnect using operational certificate, authenticated completion message, conditional update of vehicle registry. Keep hook within AWS timeout. |
| D018 | Proposed | Restrict claim policy to provisioning operations; operational policies isolate per-vehicle topics and do not authorize business services by themselves. |
| D019 | Proposed | Store certificate metadata/history separately from immutable VIN; one authorized operational TCU identity at a time (controlled rotation overlap only if explicitly designed). |

## Lifecycle and recovery

| ID | Status | Decision |
|---|---|---|
| D020 | Agreed baseline in repo | Orthogonal states: vehicle PENDING/PROVISIONING/ACTIVE/SUSPENDED/REPROVISIONING/DECOMMISSIONED; certificate NOT_ISSUED/ACTIVE/INACTIVE/REVOKED (business subset); connectivity ONLINE/OFFLINE/UNKNOWN; entitlement sync SYNCHRONIZED/PENDING/FAILED. Offline does not imply suspended. |
| D021 | Proposed | Model desired versus observed states and in-progress/error operations; confirm security operations before final states. Reconcile DynamoDB/IoT Core; no cross-service atomic transaction. |
| D022 | Agreed intent | Unauthorized ECU replacement blocked; legitimate workshop recovery supported. Preserve VIN and history when TCU changes. |
| D023 | Proposed | Authorized workshop verifies hardware authenticity, invalidates old identity, issues short-lived VIN/hardware-bound recovery authorization, provisions new CSR, confirms connection and restores entitlements. Factory claim not a recovery credential. |
| D024 | Proposed | Separate planned certificate renewal, lost-key recovery, replacement, compromise response and permanent decommissioning. |
| D025 | Proposed | Archive historical data only after security actions complete; retain minimal tombstone against accidental re-registration. |
| D026 | Proposed | Connectivity processing handles duplicate/out-of-order events and version resets; connect/disconnect can share AWS version number. |

## Service entitlements

| ID | Status | Decision |
|---|---|---|
| D027 | Agreed | Central catalogue of local, connected and hybrid services; unique stable service IDs; service versions and additions/removals supported. |
| D028 | Agreed | Country groups CG0, CG1, etc. group countries with similar requirements; retain actual country on vehicle. Market can change; group membership changes rarely. |
| D029 | Agreed | Effective vehicle services are intersection of active catalogue, country-group eligibility and platform capability; extensible future filters. |
| D030 | Agreed | Enforce allowed services both cloud-side and vehicle-side. Actual external service implementation not in project scope; define authorization interface. |
| D031 | Agreed | Named Device Shadow for versioned desired/reported entitlement synchronization, automatic recalculation after mapping changes. |
| D032 | Proposed | Store per-VIN effective entitlements separately from shadow; own entitlement version, authoritative policy version, acknowledgment and sync status. Only backend writes authoritative shadow; vehicle acknowledges via dedicated authenticated topic. |
| D033 | Proposed | Rule-change event resolves affected VINs, SQS queues recalculation, workers persist entitlements and update shadows. Backend checks current policy or stale version before granting service. Idempotent workers reject stale updates. |
| D034 | Agreed | Mandatory/legal services protected from ordinary deactivation; editing legal content outside scope. Global retirement via catalogue. Preserve historical service IDs rather than hard deletion. |
| D035 | Agreed | Ownership/payment/user management separate system; onboarding grants zero paid user-specific services by default. Base vehicle entitlements survive ownership changes; separate user entitlement interface later. |
| D036 | Proposed | Offline vehicle cannot know remote changes until reconnect; optional service-specific validity/lease and trusted time for expiry; mandatory safety/legal functions protected. |

## Persistence and monitoring

| ID | Status | Decision |
|---|---|---|
| D037 | Proposed | Simplify V1 to DynamoDB on-demand + S3, no SQL or time-series DB needed. One Vehicles table by VIN; logically separate records/tables according to access patterns, security and update rates. |
| D038 | Proposed | One ServiceConfiguration PK/SK table for catalogue, country→group mapping, group rules and platform rules; separate per-VIN calculated entitlements. Validate references and use versioned/transactional writes. |
| D039 | Proposed | Query vehicles by batch/group/country/platform via appropriate indexes, sharded if required; do not scan entire fleet for a policy change. |
| D040 | Agreed baseline in repo | Record every business/security-sensitive lifecycle transition, retaining current state independently of history. |
| D041 | Proposed | Transactional audit/outbox, durable append-only event history; S3/Glue/Athena archive and query; shadow update history captured separately; retention policy TBD. |
| D042 | Proposed | CloudWatch Logs/Logs Insights/Metrics/Alarms for operational diagnostics; CloudTrail for AWS API audit; structured application events for business audit. Filter by VIN/action/actor/component/correlation ID, no secrets. |
| D043 | Proposed | MQTT over mTLS for vehicle onboarding, confirmation and configuration; HTTPS for admin/manufacturer/workshop APIs. Large file downloads and OTA excluded. |

## Open decisions

- O01: Final registration and provisioning deadlines (one year per group or per VIN), claim limits, rotation and secure handoff interface.
- O02: Exact hardware authenticity proof and workshop recovery authorization/approval procedure (token hash alone is not hardware attestation).
- O03: Certificate rotation overlap, recovery failure handling, rollback and old-certificate revocation timing.
- O04: Offline entitlement validity per service, safe expiry behavior and mandatory-service exception rules.
- O05: User entitlement integration contract and authorization evaluation boundary.
- O06: Admin RBAC, high-risk two-person approval policy and emergency revocation.
- O07: Peak onboarding rate, concurrent connections, SLA/RTO/RPO, retention and AWS quotas; 500,000 is a fleet-size target, not a load profile.
- O08: Final physical table/key/index design, connectivity source (Fleet Indexing vs DynamoDB), batch storage and audit retention.
- O09: Final naming conventions, schema/API/topic versions, state transitions and machine-readable contracts.

## Repository review follow-ups

- `contracts/data-storage-architecture.md`: ADR-001 is PROPOSED; change target to 500,000, exclude telemetry, reconsider PostgreSQL for simplified V1.
- `contracts/schemas/vehicle-state-model.schema.json`: fix presence event ordering (same connect/disconnect version, version reset); allow operational proof before ACTIVE, distinguish desired and observed transient states.
- `contracts/schemas/vehicle-taxonomy.schema.json`: add country group reference separately from actual country, separate identity/hardware contracts, validate VIN beyond regex where applicable.
- `contracts/fdomains/processes.md`: finish CSR sequence, separate factory handoff and recovery, include service updates and reconciliation.
- `contracts/fdomains/edge.md` and `replacement.md`: retain as useful scenarios; add test references and clarify trust/authorization.
