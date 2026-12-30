# Vehicle Onboarding Backend
Vehicle onboarding securely connects new vehicles to the cloud by giving each of them a unique and trusted identity. It automates setup from the factory and manages access to connected services throughout the vehicle lifetime.
This project is to design and develop a secure, scalable, and configurable vehicle onboarding backend using AWS.
The project is aimed to improve my knowledge of connected vehicle systems engineering, AWS, Infrastructure as Code (IaC), and backend development.

## Project Objectives

- Support a target vehicle number of 500000 vehicles
- Manage vehicle registration, provisioning, certificate lifecycle, and connected service authorization
- Follow a structured approach, from system architecture and requirements to implementation and verification
- Make the system as configurable as possible, minimizing hardcoded values and avoiding source code modifications for parameter changes
- Prepare the system for AWS deployment using IaC, while performing development and testing locally as much as possible

## Current Status
- [x] All processes needed for onboarding [proces checklist](docs/process_definition.md)
- [x] General architecture of the whole system
- [ ] Conventions:
   - [x] [Identifiers](contracts/conventiones/identifiers.md)
   - [X] [Vehicle taxonomy](contracts/conventiones/vehicle-taxonomy.md)
   - [x] [Vehicle registeration template](contracts/conventiones/manufacturing-batch-registration.md)

**Process completion:**
- [x] 1. Vehicle Registration
- [ ] 2. Provisioning Group Management
- [ ] 3. Initial Vehicle Provisioning
- [ ] 4. Vehicle Lifecycle Management
- [ ] 5. Operational Credential Management
- [ ] 6. Vehicle Identity Recovery
- [ ] 7. Service Catalogue Management
- [ ] 8. Service Eligibility Management
- [ ] 9. Service Entitlement Synchronization
- [ ] 10. Monitoring and Diagnostics
- [ ] 11. Logging and Audit
- [ ] 12. Security and Failure Recovery

**Open points:**

| Open Point No. | Description | Status |
| --- | --- | --- |
| 1 | Enforce platform to architecture | |
| 2 | Enforce market name and country group | |
| 3 | Mapping country groups to country names | No necessary - next scope |
| 4 | Enforce service entitlement to use TCU part number pattern | |
| 5 | Divide API documentation in OpenAPI | |
| 6 | OpenAPI version Decision | 3.1 approved |
| 7 | Use of operation ID in API documentation for API logics | |
| 8 | Requirement checklist | |
| 9 | What if the enterprise decides to outdate or retire a platform or country? APIs | |
| 10 | Time limit on API calls for batch registration | |
| 11 | Consistency between schemas with reference | done |
| 11 | What is the recovery if the batch registeration fails? | |
| 12 | Should I allow admins to add/edit country groups? with API | |
| 13 | Seperation of vehicle and certificate lifecylce | |
| 14 | Should I use custom UUID or ops ID? | |
| 15 | Define all the roles to interacts with backend | |
| 16 | Change the screenshot of sequence diagram process 1 - code is updated | Done |
| 17 | New API for step 26 and 27 in sequence diagram: POST /batches/{batch_id}/credential-package/reissue | |


## references:
- https://docs.aws.amazon.com/wellarchitected/latest/connected-mobility-lens/cm-s01-vehicle-and-user-provisioning.html
- https://docs.aws.amazon.com/guidance/latest/agentic-vehicle-experience-on-aws/reference-partner-integrations.html
