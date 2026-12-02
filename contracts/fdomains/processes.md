## A vehicle batch is being added:
- Admin add vehicles by schema defined
- backaned search/create provisoning group
- Backend create vehicle entries in table
- Backend creates enrollment token
  - Stores SHA for vehicle entry
- Backend sends claim certificate, CA, private key, and secret to admin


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
  - needs completion
