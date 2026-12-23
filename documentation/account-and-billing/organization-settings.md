# Organization settings

{% hint style="info" %}
Only Admins in an organization can access organization settings.
{% endhint %}

View and manage your GitBook organization’s settings. These include members, sign-in methods, merge rules, billing, and plans.

<figure><img src="../.gitbook/assets/22_01_06_organization_settings@2x.png" alt="A GitBook screenshot showing the organization settings page"><figcaption><p>Your organization settings page.</p></figcaption></figure>

### Access the settings for an organization

1. In the sidebar, under **Organization**, click **Settings**.

Settings open in a dedicated screen. Your personal **Account** settings include **General**, **Notifications**, **Organizations**, and **Developer tools**. Your **Organization** settings appear in the sidebar. Click **Back to app** to return to your work.

The **Organization** group contains the following pages:

<details>

<summary>General</summary>

**Organization profile**

Update your organization’s logo and name.

**GitBook AI features**

[GitBook AI](../create-content/searching-your-content/gitbook-ai.md)-powered search lets members ask questions about your content in natural language. You can also enable GitBook AI for published content in your site’s [customization settings](../manage-your-site/customization/).

Admins can disable all AI features for your organization by going to **Organization Settings → General** and turning off **Enable GitBook AI** under **GitBook AI features**.

**Publishing**

See your organization’s GitBook domain and edit its subdomain, and choose the default docs site that visitors to that domain open.

**Danger**

Delete your organization from this section.

{% hint style="danger" %}
**Deleting an organization is permanent.** GitBook deletes all associated data. To keep organization-owned content, [move it to another organization](../create-content/content-structure/space.md#move-a-space) first.
{% endhint %}

</details>

<details>

<summary>Members</summary>

Add and remove [members](../collaborate/member-management/). You can also update each member’s [role](../collaborate/member-management/roles.md).

</details>

<details>

<summary>Audit logs</summary>

Review changes made across your organization, filter events, and export them as CSV. Available on the Enterprise plan. Learn more about [audit logs](audit-logs/).

</details>

<details>

<summary>Merge rules</summary>

Control how change requests are reviewed and merged across your organization. Organization rules apply to every section by default. Each section can inherit, replace, or disable those rules. Learn more about [merge rules](../collaborate/merge-rules.md).

</details>

<details>

<summary>GitBook Agent</summary>

Manage organization-level settings for [GitBook Agent](../gitbook-agent/overview.md).

</details>

<details>

<summary>Integrations</summary>

Check which integrations are installed for your organization. You can also [install new integrations](../manage-your-site/install-an-integration.md).

</details>

<details>

<summary>OpenAPI</summary>

Manage the OpenAPI specifications your organization’s sites use for API references.

</details>

<details>

<summary>Translations</summary>

Manage organization-wide settings for auto-translations.

</details>

<details>

<summary>Invite links</summary>

Create and manage links that let people join your organization.

</details>

<details>

<summary>Teams</summary>

[Teams](../collaborate/member-management/teams.md) group organization members. You can grant access to members of a team.

</details>

<details>

<summary>Access</summary>

Configure how members join, sign in, and get access to your organization. See [SSO & SAML](sso-and-saml/) for setup steps.

**Domains**

Click **Add domain** to add a domain. People with a verified email address on a domain you add can join the organization when they sign in. Only work email domains are accepted.

**Default role**

Choose the [role](../collaborate/member-management/roles.md) new members get when they join automatically, through an allowed email domain or your identity provider.

**Two-step authentication**

Admins can require members to use two-step authentication. Members who haven’t set it up are disabled until they do.

**Identity providers**

If you’re on the Enterprise plan, click **Add identity provider** to configure SAML single sign-on with your preferred identity provider. Use **Enforce SSO login** to require members to sign in through it. [Contact sales](mailto:sales@gitbook.com) to upgrade to Enterprise.

</details>

<details>

<summary>Billing</summary>

View your current plan and switch plans. Use the toggle to view annual prices, with 2 months free, or monthly prices. Then use the upgrade or downgrade button under each plan.

See our [billing policy](plans/billing-policy.md) to learn how we calculate charges when you change plans mid-cycle.

Click **Manage Billing** to open Stripe. There, you can manage your payment method and billing information. You can also [cancel your plan](plans/cancelling-a-plan.md). If you renew before the billing period ends, your plan continues without interruption.

</details>

### Transfer ownership of an organization

Admins share the same rights in GitBook — they can manage billing, members, and publishing — so transferring ownership means making the new owner an admin:

1. Make sure the new owner is an [admin](../collaborate/member-management/roles.md) in the organization.
2. To fully hand over, ask the other admin to remove you from the organization. You'll lose access to the organization's content.

To keep the organization but sign in with a different email address, update your email under **Account → General** in the settings screen instead.

### What happens to deleted content

Deleting an organization permanently removes all content associated with it — the same applies to deleting an account that is the sole member of an organization. If a deleted account belonged to an organization with multiple members, the organization's content — including that member's contributions — remains intact.

If content was deleted less than seven days ago, you can restore it from the **Trash**. GitBook doesn't store backups beyond this seven-day window, so content deleted more than seven days ago can't be recovered.
