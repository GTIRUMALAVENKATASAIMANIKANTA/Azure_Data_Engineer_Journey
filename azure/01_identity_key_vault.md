# RetailOps360 DEV — Azure identity and Key Vault (A05–A08)

## A05 — Region selection
Central India (Pune) lists three availability zones and South India as its paired region. Check zone support per service. No failover or zone redundancy test was performed.

## A06 — Identity and access
In Microsoft Entra ID, review the directory. In the DEV resource group, open Access control (IAM) → View my access. The user inherited Owner from the subscription. Review directory roles separately from Azure resource permissions.

## A07 — User-assigned managed identity
Create mi-retailops360-dev in rg-retailops360-dev, Central India. Apply Project=RetailOps360, Environment=DEV and Purpose=Learning. Check Azure role assignments before granting access. In Enterprise applications, filter by Managed Identities and verify the active service principal.

## A08 — Key Vault lab
1. Deploy kv-retailops360-dev in the DEV group with Standard pricing, Central India, Azure RBAC and the same tags. Soft delete was enabled and purge protection disabled for practice.
2. Restrict networking to selected networks. Save the required public IPv4 address as a single-host firewall rule.
3. Assign Key Vault Secrets Officer to the learner at vault scope for the lab.
4. Create retail-api-key with synthetic data. Keep values out of screenshots, logs and source control.
5. Create a second version and check that both versions appear.
6. Disable the older version and confirm the current version stays enabled.
7. Assign Key Vault Secrets User to the managed identity at vault scope. This grants read access across the vault. A workload read remains untested.
8. Soft-delete only the dummy secret. Use Manage deleted secrets → Recover and refresh the list. The learner reported recovery. Avoid Purge.

### Firewall incident
The portal blocked secret listing. Repeated requests to the vault's /healthstatus endpoint showed changing source IPv4 addresses in the x-ms-keyvault-network-info header. Listing worked again after the firewall update. Review temporary /32 rules and remove unused entries after practice. Cleanup remains unverified.

## References
- https://learn.microsoft.com/azure/key-vault/general/rbac-guide
- https://learn.microsoft.com/azure/key-vault/general/private-link-diagnostics
- https://learn.microsoft.com/azure/key-vault/general/key-vault-recovery
