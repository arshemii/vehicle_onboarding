# Vehicle Onboarding & Lifecycle Edge Cases

Canonical catalog of failure modes, security anomalies, and state-reconciliation scenarios across the vehicle onboarding platform. All expected backend behaviors align with the orthogonal state machines defined in `contracts/schemas/vehicle-state-model.schema.json`.

---

## 1. Initial Provisioning & Enrollment

| ID | Scenario | Expected Backend Behavior |
| :--- | :--- | :--- |
| `EC-01` | Unknown VIN attempts provisioning | Reject |
| `EC-02` | Valid VIN with incorrect enrollment token | Reject and record security event |
| `EC-03` | Valid VIN uses another group's claim certificate | Reject |
| `EC-04` | Two devices concurrently attempt to provision the same VIN | Authorize only the reserved enrollment attempt |
| `EC-05` | Provisioning succeeds but the TCU loses power before confirmation | Reconcile incomplete enrollment |
| `EC-06` | Certificate issued but not successfully stored by TCU | Controlled recovery and cleanup |
| `EC-07` | Already provisioned vehicle attempts initial provisioning again | Reject; require recovery authorization |

---

## 2. Hardware Integrity, Replacement & Cloning

| ID | Scenario | Expected Backend Behavior |
| :--- | :--- | :--- |
| `EC-08` | Vehicle loses its operational private key | Authorized reprovisioning |
| `EC-09` | Unauthorized TCU replacement | Reject |
| `EC-10` | Old TCU attempts to reconnect after replacement | Reject revoked identity |
| `EC-11` | TCU is moved into another physical vehicle | Reject mismatched identity where verifiable |
| `EC-12` | Two MQTT clients use the same operational Client ID | Detect conflict and investigate possible cloning |

---

## 3. Key Compromise & Certificate Lifecycle

| ID | Scenario | Expected Backend Behavior |
| :--- | :--- | :--- |
| `EC-13` | Claim private key is compromised | Disable or revoke claim and investigate affected group |
| `EC-14` | Operational private key is compromised | Revoke certificate and initiate recovery |
| `EC-15` | Operational certificate expires | Controlled certificate renewal |

---

## 4. Entitlements & Configuration Synchronization

| ID | Scenario | Expected Backend Behavior |
| :--- | :--- | :--- |
| `EC-16` | Vehicle market changes after import or relocation | Recalculate service entitlements |
| `EC-17` | Service removed while vehicle is offline | Enforce in cloud; synchronize after reconnect |
| `EC-18` | Old entitlement update arrives after a newer version | Reject stale configuration |

---

## 5. Lifecycle, State Consistency & Disaster Recovery

| ID | Scenario | Expected Backend Behavior |
| :--- | :--- | :--- |
| `EC-19` | Vehicle revocation succeeds but database update fails | Reconciliation workflow |
| `EC-20` | Vehicle is archived while administrative operation is ongoing | Prevent archival |
| `EC-21` | Vehicle is sold to another owner | Preserve vehicle identity; update ownership authorization |
| `EC-22` | Vehicle undergoes factory reset | Preserve operational identity where possible; otherwise recover securely |
| `EC-23` | Manufacturing registration is cancelled before provisioning | Cancel enrollment authorization |
| `EC-24` | Vehicle remains unprovisioned for several years | Expire enrollment and require controlled reauthorization |
| `EC-25` | Backend is restored from an old database backup | Reconcile certificates and security states with IoT Core before granting access |
