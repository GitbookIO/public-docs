---
description: >-
  Control personal API token access and use service accounts for organization
  automation.
keywords:
  - service accounts
  - personal API tokens
  - API access
  - automation
  - service account tokens
  - OAuth apps
  - GitBook MCP
---

# API access and service accounts

Service accounts give automation a dedicated GitBook identity. Organization admins manage them, their access, and their credentials.

Use a service account for shared or long-running automation. Use a personal API token only when automation must act as its creator.

{% hint style="info" %}
Service accounts are available on Pro, Enterprise, and Community plans. Personal API token controls are available on every plan.
{% endhint %}

### Choose personal API tokens or service accounts

A personal API token acts as the person who created it. Its access follows that person’s organization membership and permissions. See [account-settings.md](../../account-and-billing/account-settings.md "mention") for token settings.

A service account is a dedicated identity for automation, integrations, and AI agents. It belongs to one organization, can’t sign in, and doesn’t use a paid seat. Its credentials can access only that organization, within the account’s permissions.

Service account access comes from its role, team membership, and content permissions. See [roles.md](roles.md "mention") and [permissions-and-inheritance.md](permissions-and-inheritance.md "mention") for how access is calculated.

### Control personal API token access

**Allow personal API tokens** is on by default. It controls whether members’ personal API tokens can access your organization.

Turning it off blocks personal API tokens from accessing this organization. It doesn’t delete those tokens. It also doesn’t stop them from working in another organization their owner can access.

This control doesn’t affect service account tokens, GitBook OAuth access tokens, or normal app sessions.

To change the organization default:

1. In your organization, go to **Settings → Access → Enforcements**.
2. Select or clear **Allow personal API tokens**.

You can override the organization setting for a member. Open the member’s details, then set their personal API token access to one of these options:

* **Default.** Follows the organization setting.
* **Allow.** Permits the member’s personal API tokens when the organization blocks them.
* **Block.** Blocks the member’s personal API tokens when the organization allows them.

{% hint style="info" %}
This setting controls token access to the organization. It doesn’t list personal tokens or let admins revoke an individual member’s personal tokens.
{% endhint %}

### Create and configure a service account

Service accounts are managed separately from members. They appear in the **Service accounts** tab, not in the regular members list.

To create a service account:

1. In your organization, go to **Settings → Access → Service accounts**.
2. Click **Create service account**.
3. Enter a name that identifies the automation.
4. Click **Create**.

New service accounts start with the **Reader** role. Open the account to change its role, add it to teams, or grant direct content access.

SSO, two-step authentication, SCIM provisioning, and the personal API token block don’t apply to the service account itself. An organization admin must still meet the organization’s two-step authentication requirement when approving an OAuth connection.

### Create and manage service account API tokens

Service account tokens authenticate API requests as the service account. Store each secret in a secure secret manager.

To create a token:

1. In **Settings → Access → Service accounts**, open the service account.
2. Open **API tokens**.
3. Click **Create new API token**.
4. Enter a label, then choose the token settings.
5. Create the token and copy its secret.

GitBook shows the secret once. Store it before closing the dialog.

Choose the token settings that the automation needs:

* **Access:** **Read & write** or **Read only**.
* **Expiration:** 7, 30, 60, or 90 days, a **Custom** date, or **No expiration**.
* **IP restrictions:** Add an **Allow** or **Deny** rule for an IP address or CIDR range.

#### Rotate a token

Rotate a token before it expires, or when you need to replace its secret:

1. Open the token’s **⋯** menu and select **Rotate**.
2. Create and securely store the replacement secret.
3. Update and test the automation with the replacement secret.
4. Choose when the previous secret stops working: **Now**, **1 hour**, or **24 hours**.

Choose **Now** if you suspect the previous secret is exposed.

#### Revoke credentials

Deleting a token prevents that token from being used. Deleting a service account removes the account and its credentials.

### Connect OAuth apps and AI agents

A service account can connect an OAuth app or AI agent, including [gitbook-mcp.md](../../docs-as-code/gitbook-mcp.md "mention"). Use the service account’s OAuth or MCP connection details when you configure the client.

An organization admin approves the connection. If your organization requires two-step authentication, the approving admin must complete it. Connected apps act as the service account within its organization.

To review connected apps:

1. In **Settings → Access → Service accounts**, open the service account.
2. Open **Authorized apps**.
3. Select an app to inspect its permissions.
4. Revoke access when the app no longer needs it.

### Move automation to a service account

Move existing automation with this checklist:

1. Create a service account with the access the automation needs.
2. Create its API token or connect its OAuth app.
3. Update and test the automation.
4. Revoke the old personal API token when it is no longer needed.
5. Optionally, block personal API tokens across the organization and add deliberate member exceptions.
