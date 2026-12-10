---
description: Set up SCIM provisioning with Okta.
hidden: true
noIndex: true
noRobotsIndex: true
---

# Set up SCIM with Okta

Before you configure Okta, finish the GitBook steps in [SCIM provisioning](./).

## Set up SCIM in Okta

In the Okta Admin Console, complete the following steps:

1. Open **Applications and Resources → Applications → Browse App Catalog**.
2. Search for **SCIM 2.0 Test App (Header Auth)**, then select **Add Integration**.
3. Enter an **Application label**, then select **Next**.
4. Leave the SAML URL fields blank. Set **Application username format** to **Email**, then select **Done**.
5. Open **Provisioning → Integration → Edit** or **Configure API Integration**, then select **Enable API integration**.
6. Paste the GitBook SCIM URL into **Base URL**.
7. In **API Token**, enter `Bearer YOUR_SCIM_TOKEN`, replacing `YOUR_SCIM_TOKEN` with the token from GitBook.
8. Select **Test API Credentials**, then select **Save**.
9. In **Provisioning → To App**, select **Edit**.
10. Enable **Create Users**, **Update User Attributes**, and **Deactivate Users**. Disable **Set password when creating new users** and **Sync Password**, then select **Save**.
11. In **Assignments → Assign**, select **Assign to People** or **Assign to Groups**, then assign the people to provision.
12. To provision teams, create a separate group in **Directory → Groups**. Add people who are assigned to the application.
13. Return to the application and open **Push Groups → Push Groups → Find groups by name**.
14. Select the group and choose **Create Group**. Leave **Push group memberships immediately** selected, then select **Save**.

## How Okta syncs

App assignment decides who gets a GitBook membership. **Push Groups** decides which GitBook teams they belong to. Use separate groups for these jobs.

A person can be assigned through several groups. They stay active in GitBook while any assignment remains. Removing the last assignment disables their GitBook membership. Assigning them again restores the same membership.

In Okta, only pushed groups in **Push Groups** sync.

Leave **Import Groups** enabled in the Okta app. Turning it off makes Okta delete its imported app groups.

Pausing a pushed group stops membership updates. GitBook keeps the current members. Resuming the push applies changes made in the meantime.

If you unlink a pushed group with **Leave the group in the target app**, Okta sends nothing to GitBook. The team keeps its members, permissions, and SCIM badge. To remove it, an organization admin removes the team in GitBook.

## Troubleshooting

### Okta group rename after an outage

If you rename a group in Okta while GitBook can’t be reached, **Retry All Groups** can succeed but send the old group name. The GitBook team keeps the old name.

Rename the group in Okta again. GitBook then renames the same team and keeps its members. Okta recovers other changes after an outage with **Retry All Groups**.
