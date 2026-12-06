# Manufacturing Batch Registration — System Requirements

**Architecture & Diagrams:**
- [Diagram code](../architecture/manufacturing_batch-registration.sd)
- [Sequence diagram](../architecture/manufacturing_batch-registration.png)
- [Functional diagram](../architecture/manufacturing_batch-registration_functional.png)

**Configuration and Contracts:**
- [Configuration parameters](/config/defaults.yaml)
- [Registration schema](/contracts/schemas/manufacturing-batch-registration.schema.json)
- [REST API contract](/contracts/api/openapi.yaml)

**Assumption:**
- All vehicles in a batch share the same specifications

**Open points:**
- Allowed platform names --> architectural enforcement
- Allowed market names --> architectural enforcement + country group to country list map
- TCU part number shall enforce services in service calculation


## 1. Registration Access

### MBR-L1-001
The manufacturing batch registration function shall provide authorized administrators with the possibility to register new vehicles.

#### Level 2 Requirements

- **MBR-L2-001-01:** The manufacturing batch registration function shall verify the identity of the requesting administrator.
- **MBR-L2-001-02:** The manufacturing batch registration function shall verify the registration permission of the requesting administrator.
- **MBR-L2-001-03:** The manufacturing batch registration function shall reject unauthorized registration requests.

## 2. Registration Validation

### MBR-L1-002
The manufacturing batch registration function shall validate the received registration request before registering vehicles.

#### Level 2 Requirements

- **MBR-L2-002-01:** The manufacturing batch registration function shall validate the received data against the defined registration schema.
- **MBR-L2-002-02:** The manufacturing batch registration function shall reject a batch containing duplicate VINs.
- **MBR-L2-002-03:** The manufacturing batch registration function shall reject the registration of an already registered VIN.
- **MBR-L2-002-04:** The manufacturing batch registration function shall prevent repeated execution of the same registration request.

## 3. Provisioning Group Assignment

### MBR-L1-003
The manufacturing batch registration function shall assign each manufacturing batch to an eligible provisioning group.

#### Level 2 Requirements

- **MBR-L2-003-01:** The manufacturing batch registration function shall request an eligible provisioning group from the Claim Manager.
- **MBR-L2-003-02:** The manufacturing batch registration function shall request the creation of a provisioning group if no eligible group exists.
- **MBR-L2-003-03:** The manufacturing batch registration function shall reserve the required vehicle capacity within the selected provisioning group.
- **MBR-L2-003-04:** The manufacturing batch registration function shall store the relationship between the manufacturing batch and its provisioning group.

## 4. Vehicle Registration

### MBR-L1-004
The manufacturing batch registration function shall store the registered manufacturing batch and its vehicles in the backend.

#### Level 2 Requirements

- **MBR-L2-004-01:** The manufacturing batch registration function shall assign a unique identifier to each manufacturing batch.
- **MBR-L2-004-02:** The manufacturing batch registration function shall register each new vehicle with the lifecycle status PENDING.
- **MBR-L2-004-03:** The manufacturing batch registration function shall associate each registered vehicle with its manufacturing batch.

## 5. Enrollment Credential Preparation

### MBR-L1-005
The manufacturing batch registration function shall prepare the credentials required for initial vehicle provisioning.

#### Level 2 Requirements

- **MBR-L2-005-01:** The manufacturing batch registration function shall generate a unique enrollment token for each vehicle.
- **MBR-L2-005-02:** The manufacturing batch registration function shall store the SHA-256 hash of each enrollment token.
- **MBR-L2-005-03:** The manufacturing batch registration function shall assign an expiration date to each enrollment authorization.
- **MBR-L2-005-04:** The manufacturing batch registration function shall store the manufacturing credential package in protected storage.
- **MBR-L2-005-05:** The manufacturing batch registration function shall provide authorized access to the credential package only after successful registration.

## 6. Operation Tracking and Recovery

### MBR-L1-006
The manufacturing batch registration function shall provide traceability of each registration operation.

#### Level 2 Requirements

- **MBR-L2-006-01:** The manufacturing batch registration function shall record the status of each registration operation.
- **MBR-L2-006-02:** The manufacturing batch registration function shall report the registration result to the requesting administrator.
- **MBR-L2-006-03:** The manufacturing batch registration function shall record an audit event for each registration outcome.
