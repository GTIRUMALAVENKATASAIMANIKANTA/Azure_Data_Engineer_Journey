# Module 04 — Azure foundation portal runbook (A01–A04)

## Scope and safety
Personal DEV lab, Pay-As-You-Go. No production or real customer data.
The documented monthly budget is an alert threshold, not a spending cap.
Review pricing/quotas and obtain explicit spending agreement before deploying
any billable service. Never expose account IDs, credentials or personal email.

## Portal verification (A01–A03)
1. Open https://portal.azure.com and sign in.
2. Search Subscriptions; open the intended active subscription and check
   subscription name, directory, status and role.
3. Open Cost Management > Budgets at subscription scope; inspect existing
   budgets before creating a new one.
4. If not already present, configure `retailops360-learning-budget`,
   monthly, INR 10, using the verified billing currency and suitable dates.
5. Configure Actual 50%, Actual 100%, Forecasted 100%, recipient email
   controlled by learner; no action group. Create, then reopen summary
   to verify. Do not duplicate the existing budget.
6. Cost evaluation and notifications may lag. No action group means no
   automatic response, and budgets themselves never cap consumption.

## Resource group (A04)
1. Search Resource groups. Check subscription and existing group list.
2. If absent, select Create; name `rg-retailops360-dev`, location Central India.
3. On Tags enter Project=RetailOps360, Environment=DEV, Purpose=Learning.
4. Select Review + create and verify details before Create.
5. Open group Overview; verify location, tags, no resources.
   An empty resource group itself doesn't incur a service charge; contained
   resources may. Group location is metadata location, not a requirement
   for each contained resource to be in that same region.
6. To clean up only disposable groups, inspect *all* contained resources,
   dependencies, backups and locks before deleting. Confirm exact group name
   only after approval; a group deletion may permanently remove everything
   inside. Never delete production or automatically managed infrastructure
   merely because its name is unfamiliar.

## Evidence (30 December 2026)
Portal screenshots showed active subscription, INR 10 monthly budget,
three configured alert conditions, and DEV group with three tags and zero
resources. No billable workload deployment, actual email delivery, cost
cap, complete deletion audit, or independent assessment was verified.
Screenshots with account information are not stored in Git.

## References
- https://learn.microsoft.com/azure/azure-portal/azure-portal-overview
- https://learn.microsoft.com/azure/azure-resource-manager/management/overview
- https://learn.microsoft.com/azure/azure-resource-manager/management/manage-resource-groups-portal
- https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- https://learn.microsoft.com/azure/azure-resource-manager/management/delete-resource-group
