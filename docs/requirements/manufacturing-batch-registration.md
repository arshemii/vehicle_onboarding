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
- country groups repository cannot be modified (dedicated API will be used)
- Different manufacturing bacthes can belong to a single prov. group
- Each provisioning group has a dedicated claim certificate
- we will use only country group. no country code
- Admin UUID considered emental use of UUID in AWS / it is not included in batch registeration schema
- authorization status management will be done in process 3 (now enrollment-authorization.schema.json cannot enforce the status and date inconsistencies)
- Define how the Claim Manager calculates the deadline in Process 2
- The Claim Manager shall provide the provisioning deadline of the assigned provisioning group.
- The manufacturing batch registration function shall use this deadline as the initial enrollment authorization expiration date.
- The current design handles package expiration, but it does not provide a recovery mechanism for an administrator who still needs the credentials (In todo list, we have it by adding a new API end). Process 2 will cover

**Labels:**
- CinD:  Covered in design
- NCinD: Not covered in design
- IMP:   Implemented by software


## 1. Registration Access

### MBR-L1-001
The manufacturing batch registration function shall provide authorized administrators with the possibility to register new vehicles.

#### Level 2 Requirements

- **MBR-L2-001-01:** [CinD: JWT token] The manufacturing batch registration function shall verify the identity of the requesting administrator.
- **MBR-L2-001-02:** [NCinD: User groups] The manufacturing batch registration function shall verify the registration permission of the requesting administrator.
- **MBR-L2-001-03:** [CinD: JWT token] The manufacturing batch registration function shall reject unauthorized registration requests.

## 2. Registration Validation

### MBR-L1-002
The manufacturing batch registration function shall validate the received registration request before registering vehicles.

#### Level 2 Requirements

- **MBR-L2-002-01:** [CinD: OpenAPI POST /batch] The manufacturing batch registration function shall validate the received data against the defined registration schema.
- **MBR-L2-002-02:** [CinD: OpenAPI POST /batch] The manufacturing batch registration function shall reject a batch containing duplicate VINs.
- **MBR-L2-002-03:** [CinD: OpenAPI POST /batch] The manufacturing batch registration function shall reject the registration of an already registered VIN.
- **MBR-L2-002-04:** [NCinD: Idemopotency key?] The manufacturing batch registration function shall prevent repeated execution of the same registration request.
- **MBR-L2-002-05:** The manufacturing batch registration function shall associate each idempotency key with the authenticated administrator and the normalized request hash.
- **MBR-L2-002-06:** The manufacturing batch registration function shall reject a repeated request if its payload differs from the original request associated with the same idempotency key.

## 3. Provisioning Group Assignment

### MBR-L1-003
The manufacturing batch registration function shall assign each manufacturing batch to an eligible provisioning group.

#### Level 2 Requirements

- **MBR-L2-003-01:** [CinD: Sequence Diagram] The manufacturing batch registration function shall request an eligible provisioning group from the Claim Manager.
- **MBR-L2-003-02:** [CinD: Sequence Diagram] The manufacturing batch registration function shall request the creation of a provisioning group if no eligible group exists.
- **MBR-L2-003-03:** [CinD: Sequence Diagram] The manufacturing batch registration function shall reserve the required vehicle capacity within the selected provisioning group.
- **MBR-L2-003-04:** [CinD: Sequence Diagram] The manufacturing batch registration function shall store the relationship between the manufacturing batch and its provisioning group.

## 4. Vehicle Registration

### MBR-L1-004
The manufacturing batch registration function shall store the registered manufacturing batch and its vehicles in the backend.

#### Level 2 Requirements

- **MBR-L2-004-01:** [CinD: identifier schema]The manufacturing batch registration function shall assign a unique identifier to each manufacturing batch.
- **MBR-L2-004-02:** [CinD] The manufacturing batch registration function shall register each new vehicle with the lifecycle status PENDING.
- **MBR-L2-004-03:** [[NCinD] The manufacturing batch registration function shall associate each registered vehicle with its manufacturing batch.
- **MBR-L2-004-04:** [CinD] The manufacturing batch registration function shall derive the vehicle cohort from the brand, model, country group and production period of the registered vehicle.
- **MBR-L2-004-05:** The manufacturing batch registration function shall conditionally create vehicle records only if their VINs do not already exist.
- **MBR-L2-004-06:** The manufacturing batch registration function shall atomically commit the manufacturing batch, vehicle records, enrollment authorizations, provisioning group capacity reservation and operation result.

## 5. Enrollment Credential Preparation

### MBR-L1-005
The manufacturing batch registration function shall prepare the credentials required for initial vehicle provisioning.

#### Level 2 Requirements

- **MBR-L2-005-01:** [CinD: Sequence Diagram] The manufacturing batch registration function shall generate a unique enrollment token for each vehicle.
- **MBR-L2-005-02:** [CinD: Sequence Diagram] The manufacturing batch registration function shall store the SHA-256 hash of each enrollment token.
- **MBR-L2-005-03:** [CinD: Sequence Diagram] The manufacturing batch registration function shall assign an expiration date to each enrollment authorization.
- **MBR-L2-005-04:** [CinD: Sequence Diagram] The manufacturing batch registration function shall store the manufacturing credential package in protected storage.
- **MBR-L2-005-05:** [CinD: Sequence Diagram] The manufacturing batch registration function shall provide authorized access to the credential package only after successful registration.
- **MBR-L2-005-06:** The manufacturing batch registration function shall preserve the registration result after expiration of the manufacturing credential package.
- **MBR-L2-005-07:** The manufacturing batch registration function shall inform the requesting administrator when the manufacturing credential package is no longer available.

## 6. Operation Tracking and Recovery

### MBR-L1-006
The manufacturing batch registration function shall provide traceability of each registration operation.

#### Level 2 Requirements

- **MBR-L2-006-01:** [CinD: Sequence Diagram] The manufacturing batch registration function shall record the status of each registration operation.
- **MBR-L2-006-02:** [CinD: Sequence Diagram] The manufacturing batch registration function shall report the registration result to the requesting administrator.
- **MBR-L2-006-03:** [NCinD] The manufacturing batch registration function shall record an audit event for each registration outcome.
- **MBR-L2-006-04:** The manufacturing batch registration function shall preserve the COMPLETED operation status if credential download URL generation fails after successful database registration.
- **MBR-L2-006-05:** The manufacturing batch registration function shall allow authorized retrieval of the registration result using the original idempotency key without repeating registration.
