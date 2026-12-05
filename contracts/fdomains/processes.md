## A vehicle batch is being added:
- Admin add vehicles by schema defined
- backaned search/create provisoning group
- Backend create vehicle entries in table
- Backend creates enrollment token
  - Stores SHA for vehicle entry
- Backend sends claim certificate, CA, private key, and secret to admin

Open points: how to transfer the token and cert to vehicle?

## A vehicle first provisioning
- Vehicle sends provisioning request
  - certificate is sent
  - Enrollment token is sent
 - Backend validates the request:
   - Is VIN registered?
   - is its status pending?
   - Is claim certificate matches batch?
   - Is claim certificate macthes provisioning group?
   - Is vehicle secret for enrollment valid?
   - Is claim certificate authorized?
   - Any conflicting provising?
  - Provisioning is allowed
  - Provisioning templates start
  - needs completion / correction for CSR-based


Note: Use conditional table updates to prevent two provisioning attempts from claiming the same vehicle & Consume the token after successful provisioning, with a controlled retry mechanism for incomplete provisioning.

## Authentications

- Connection authorization -> Can this TCU connect to the cloud?
- Service authorization -> Can this vehicle use this particular service?
- Local service activation -> Should this functionality be enabled inside the vehicle?

The backend should validate that the authenticated identity belongs to the VIN, the presented operational credential is authorized, the vehicle lifecycle status permits service usage, Remote Parking is currently entitled, and any service-specific operating conditions are satisfied.


## Provisionings
- Initial manufacturing provisioning
- Authorized workshop or equivalent trusted recovery process + temporary credentials
- Existing authorized identity + new CSR

### History
- recording every security-sensitive and business-level lifecycle transition
- 
