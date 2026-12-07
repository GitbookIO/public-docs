---
description: Set up SCIM provisioning with Microsoft Entra ID.
hidden: true
noIndex: true
noRobotsIndex: true
---

# Set up SCIM with Microsoft Entra ID

Before you configure Microsoft Entra ID, finish the GitBook steps in [SCIM provisioning](./).

## Set up SCIM in Microsoft Entra ID

Complete the following steps in the Microsoft Entra admin center:

1. Open your GitBook application under **Entra ID → Enterprise apps**. To add one, select **New application → Create your own application**, then choose the **Non-gallery** option.
2. Open **Provisioning → New configuration**. Under **Admin credentials**, select **Bearer authentication**.
3. Paste the GitBook SCIM URL into **Tenant URL**.
4. Paste the SCIM token into **Secret token**.
5. Select **Test connection**, then select **Create**.
6. Open **Provisioning → Settings**, then set **Scope** to **Sync only assigned users and groups**.
7. Under **Attribute mapping → Users**, keep **Create**, **Update**, and **Delete** enabled.
8. Keep the default mappings, including `userPrincipalName` → `userName`, `mail` → `emails[type eq "work"].value`, and `active`.
9. Populate each assigned person’s **Email** field.
10. To provision teams, open **Provisioning → Mappings → Provision Microsoft Entra ID Groups**.
11. Set **Enabled** to **Yes**, keep **Create**, **Update**, and **Delete** selected, and retain the default group mappings.
12. Open **Users and groups → Add user/group**, then assign the people or groups to provision.
13. Return to the provisioning **Overview**, then select **Start provisioning**.

The Entra ID base URL ends with `?aadOptscim062020`. Copy it exactly as GitBook shows it.

## How Entra ID syncs

A person can be assigned through several groups. They stay active in GitBook while any assignment remains. Removing the last assignment disables their GitBook membership. Assigning them again restores the same membership.

Restoring a person deleted in Entra ID reactivates the same membership. It also adds them back to their synced teams.

## Troubleshooting

### Entra ID quarantine

Repeated credential errors put the Entra ID provisioning job in quarantine. Enter the current SCIM token in **Secret token**, select **Test connection**, then restart provisioning.

Also confirm that each assigned person has the **Email** field filled in. Their sign-in name doesn’t fill the email GitBook needs.

### Entra ID Provision on demand

**Provision on demand** checks only the objects you select. For a group, it checks up to five people. A “Skipped” result doesn’t mean the whole group is up to date in GitBook. The normal provisioning cycle applies all changes.
