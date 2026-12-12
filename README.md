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
**Open points:**
- Allowed platform names in schema --> architectural enforcement
- Allowed market names in schema --> architectural enforcement + country group to country list map
- TCU part number shall enforce services in service calculation
- Modular OpanAPI file + openAPI version + post for registeration [important]
- Use of operation ID for API logic
- Requirement checklist
- What if the enterprise decids to outdate or retire a platform?
- Time limit on API calls for batch registeration
- Consistency between schemas with reference
- 

## references:
- https://docs.aws.amazon.com/wellarchitected/latest/connected-mobility-lens/cm-s01-vehicle-and-user-provisioning.html
- https://docs.aws.amazon.com/guidance/latest/agentic-vehicle-experience-on-aws/reference-partner-integrations.html
