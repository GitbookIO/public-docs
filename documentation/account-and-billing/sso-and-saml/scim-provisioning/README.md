---
description: >-
  Provision organization members and teams from your identity provider with
  SCIM.
hidden: true
noIndex: true
noRobotsIndex: true
---

# SCIM provisioning

System for Cross-domain Identity Management (SCIM) provisioning creates and manages organization memberships and teams from your identity provider. A connection can use SAML sign-in, SCIM provisioning, or both.

## Requirements

You need the following before you configure SCIM provisioning:

* An Enterprise plan.
* An organization admin role.
* At least one verified email domain in **Settings → Access → Domains**. Verify the domain with a DNS TXT record.

A connection provisions only people whose email is on its email domains. For example, a connection for `mycompany.com` can provision `firstname.lastname@mycompany.com`. A domain belongs to one connection only.

## Set up SCIM provisioning in GitBook

1. In **Settings → Access → Identity providers**, click **Add identity provider**.
2. Enter a **Name**. Members see this name on the sign-in button.
3. Choose **Okta**, **Entra ID**, or **Other IdP**, then click **Set up**.
4. Choose the **Email domains**.
5. Under **SCIM provisioning**, click **Set up**.
6. Copy the SCIM base URL and SCIM token.

![The Add identity provider dialog with a name field and the choices Okta, Entra ID, and Other IdP.](../../../.gitbook/assets/04-add-identity-provider-dialog.png)

GitBook shows the token only once. Paste it into your identity provider before closing the window.

SCIM shows **Pending** until your identity provider sends its first request. It then shows **Ready**.

![An Okta connection with SAML sign-in set to Pending, SCIM provisioning set to Ready, and the default role and team settings.](../../../.gitbook/assets/15-okta-connection-dialog.png)

To rotate the token, select **Rotate SCIM token…** in the connection menu. You can also select **Rotate…** in the SCIM dialog. The old token stops working at once.

After you rotate the token, your identity provider stops provisioning until you enter the new token. Existing people and teams stay the same.

![The SCIM provisioning dialog showing the SCIM base URL, the end of the SCIM token, the Rotate button, and the steps in Okta.](../../../.gitbook/assets/16-okta-scim-provisioning-dialog.png)

The **Default role** and **Default team** apply only when GitBook creates a membership. GitBook sets the role at provisioning and doesn’t update it afterward. A team managed by an identity provider can’t be the default team.

If you remove an email domain from a connection that already manages people, GitBook asks you to confirm before it unlinks people on that domain. People on the connection’s other domains stay linked.

## Set up your identity provider

Choose your identity provider:

* [set-up-scim-with-okta.md](set-up-scim-with-okta.md "mention")
* [set-up-scim-with-microsoft-entra-id.md](set-up-scim-with-microsoft-entra-id.md "mention")
* Any other SCIM 2.0 client: follow [Other identity providers](./#other-identity-providers).

## Other identity providers

In your identity provider’s SCIM 2.0 settings, paste the SCIM base URL. Authenticate with the SCIM token as a bearer token in the `Authorization` header.

## What syncs

### People

SCIM creates a GitBook account, or uses an existing account with the same email. It adds the organization membership with the SCIM badge.

When you deactivate a person in your identity provider, GitBook disables their membership and keeps their role and teams. Reactivating them restores the membership. Deleting a person also disables their membership, but their GitBook account stays.

Profile changes update the directory name. They don’t change the GitBook account email. SCIM can’t disable or remove the last active organization admin.

When SCIM links a person who is already a member, they keep their role and teams. The **Default role** and **Default team** apply only to new memberships.

### Groups

SCIM groups become GitBook teams with the SCIM badge. Your identity provider manages team names, members, and team roles. You still grant content permissions for these teams in GitBook. GitBook shortens team names longer than 64 characters.

A local team with the same name remains a separate team. Nested groups aren’t provisioned by Okta, Entra ID, or GitBook. Removing everyone from a group keeps the empty team.

Deleting a group deletes its team and permissions. Organization memberships and permissions granted directly to a person stay. Recreating the group doesn’t restore the team’s permissions.

Access changes apply automatically within seconds.

![The Teams list with three teams that have SCIM badges.](../../../.gitbook/assets/23-teams-list.png)

## Manage synced members and teams in GitBook

GitBook locks member disablement and role changes for SCIM members. Change access in your identity provider.

Remove a SCIM member or team in GitBook only for urgent situations. GitBook provisions it again unless you also remove it in your identity provider. A member disabled by SCIM stays disabled through invites and domain joins until your identity provider reactivates them.

After an organization admin removes a SCIM member, the identity provider can provision them again. They don’t regain old team memberships until the identity provider sends team updates again.

![The Members list with SCIM badges and the member menu open, where Disable member is locked and points to the identity provider.](../../../.gitbook/assets/21-scim-member-actions-menu.png)

## Delete a connection

In the connection menu, select **Delete…**. Choose what happens to members provisioned through the connection:

* **Leave members as they are**.
* **Disable all members**.
* **Remove all members**.

Members can no longer sign in through the connection. Its SCIM token stops working at once. Teams created from its groups remain normal GitBook teams.

Deleting a connection and creating a new one starts fresh provisioning. GitBook reuses existing accounts, but the new connection creates new teams. GitBook doesn’t take over the kept teams, even when names match.

![The delete connection dialog with the options Leave members as they are, Disable all members, and Remove all members.](../../../.gitbook/assets/14-delete-connection-dialog.png)

## Request limits

Identity provider admins can expect these limits on SCIM requests:

* GitBook rejects requests larger than 1 MiB with a 413 error. Send smaller requests.
* GitBook answers requests that exceed the rate limit with a 429 error and a retry delay. Your identity provider retries the request after that delay.

## Enforce SSO

**Enforce SSO login** is a separate switch on the same **Access** page. Learn how to configure it in [..](../ "mention")
