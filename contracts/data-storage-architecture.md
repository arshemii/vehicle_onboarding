# ADR-001: Polyglot Data Storage & Persistence Architecture

- **Status:** PROPOSED
- **Date:** 2026-12-05
- **Target Scale:** 100,000+ connected vehicles

## Context

The vehicle onboarding and lifecycle platform handles distinct data workloads ranging from sub-second mTLS provisioning handshakes and concurrency-sensitive enrollment locks to relational catalog mappings, continuous telemetry streams, and multi-year compliance archives. A single database engine cannot optimize for all access patterns simultaneously without sacrificing latency, referential integrity, or storage cost.

## Proposed Storage Allocation

### 1. High-Throughput Operational State (NoSQL / Managed Index)

Low-latency, key-value lookups by `vin` or `provisioningGroupId` with atomic conditional writes and native TTL expiration.

| Dataset / Table | Proposed Store | Architectural Rationale |
| :--- | :--- | :--- |
| **Vehicle registry** | Amazon DynamoDB | Fast VIN-based access and conditional updates |
| **Operational certificate metadata** | Amazon DynamoDB | Frequent identity lookup and lifecycle management |
| **Enrollment authorizations** | Amazon DynamoDB | Expiration (TTL), conditional updates, and concurrency control |
| **Calculated vehicle entitlements** | Amazon DynamoDB | Low-latency service authorization at runtime |
| **Current connectivity** | Amazon DynamoDB *or* AWS IoT Fleet Indexing | Tracks ephemeral operational connection state (`ONLINE` / `OFFLINE`) |

---

### 2. Relational Master Data & Configuration (RDBMS)

Normalized catalog and mapping tables requiring foreign-key referential integrity, transactional consistency, and multi-attribute administrative filtering.

| Dataset / Table | Proposed Store | Architectural Rationale |
| :--- | :--- | :--- |
| **Brands, models and platforms** | PostgreSQL | Relational master data (`vehicle-taxonomy` hierarchy) |
| **Manufacturing batches** | PostgreSQL *or* Amazon DynamoDB | Pending evaluation of administrative query patterns vs. factory ingestion volume |
| **Service Catalogue** | PostgreSQL | Referential integrity across available connected services |
| **Market-Service Mapping** | PostgreSQL | Relational many-to-many mapping (`market` to eligible services) |
| **Platform-Service Mapping** | PostgreSQL | Relational many-to-many mapping (`platform` to supported services) |

---

### 3. Telemetry & Sensor Streams (Time-Series)

High-frequency append-only vehicle measurements requiring automated retention tiering and time-bucketed queries.

| Dataset / Table | Proposed Store | Architectural Rationale |
| :--- | :--- | :--- |
| **Vehicle speed, temperature, battery measurements** | Time-series database (e.g., Amazon Timestream) | Optimized for high-throughput ingestion and time-window aggregation |

---

### 4. Cold Archive & Observability (Object Storage & Logs)

Immutable historical records and operational diagnostics decoupled from hot transactional databases.

| Dataset / Table | Proposed Store | Architectural Rationale |
| :--- | :--- | :--- |
| **Old vehicle history** | Amazon S3 + Athena | Low-cost long-term storage with on-demand SQL querying |
| **Historical service configurations** | Amazon S3 + Athena | Infrequent historical audit and configuration diff queries |
| **Backend technical logs** | Amazon CloudWatch + S3 | Real-time operational diagnosis and long-term log retention |

---

## Open Decisions Required Before Acceptance

1. **Current connectivity (`DynamoDB` vs. `AWS IoT Fleet Indexing`):** Decide whether connectivity state is queried primarily per-VIN (favoring a DynamoDB attribute guarded by `event_version_number`) or via fleet-wide dynamic search queries (favoring IoT Fleet Indexing).
2. **Manufacturing batches (`PostgreSQL` vs. `DynamoDB`):** Finalize based on whether operations teams require ad-hoc multi-column filtering across batches (`PostgreSQL`) or strict single-key batch counter updates during factory provisioning (`DynamoDB`).
