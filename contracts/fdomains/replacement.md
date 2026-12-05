## Vehicle Identity Recovery and TCU Replacement Management
### 1 Workshop authentication
- An authorized technician authenticates through a dedicated workshop application, using an appropriately restricted Cognito identity or enterprise identity provider.

### 2 Replacement authorization
- Technician submits VIN, old TCU identity, new TCU serial number, service-order reference and replacement reason. Backend verifies the technician's authority and the replacement unit's authenticity.


### 3 Invalidate old operational identity
- Backend blocks the old TCU, revokes its operational certificate, disconnects its MQTT session and marks the vehicle as REPROVISIONING.


### 4 Issue recovery authorization
- Backend issues a short-lived enrollment authorization associated with that VIN and the replacement hardware.


### 5 Provision replacement TCU
- New TCU generates its private key and CSR, obtains a new operational certificate and proves successful operational connectivity.


### 6 Restore vehicle operation
- Backend associates the new certificate and TCU with the existing vehicle record, restores ACTIVE status and resynchronizes service entitlements.
