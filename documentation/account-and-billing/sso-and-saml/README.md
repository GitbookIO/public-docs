---
description: Learn how to share your GitBook content via SSO & SAML
---

# SSO & SAML

Control organization access with email domains or SAML single sign-on (SSO). Configure both in your organization’s **Settings** → **Access**.

## Single sign-on via email domain

Add a domain to let people with matching email addresses join your organization when they sign in.

To add a domain:

1. In **Settings → Access → Domains**, select **Add domain**.
2. Enter the domain, such as `mycompany.com`.
3. Add a DNS TXT record with the **Name** and **Value** that GitBook shows. The value starts with `gitbook-verification=`.
4. Select **Check again**.

The domain status is **Pending** until GitBook finds the record. DNS changes can take up to 48 hours. When GitBook finds the record, the status becomes **Verified**.

![The Access page in organization settings, with a verified domain, an Okta identity provider connection, and the Enforce SSO login switch.](../../.gitbook/assets/11-access-management-configured.png)

Each domain has an **Auto-join** switch. It lets anyone signing in with an email address on that domain automatically join the organization. Each domain has its own **Role** and **Team**. Auto-join doesn’t work until the domain is verified.

To also cover email addresses on subdomains, such as `name@team.mycompany.com`, open the domain and turn on **Include subdomains**.

{% hint style="warning" %}
With Auto-join enabled, as users join your organization, you are billed for those users.
{% endhint %}

Only work email domains are accepted. Personal email domains, such as `gmail.com`, can’t be added.

In **Settings → Access → New members**, set the **Default role** for new members who join automatically through an allowed email domain or the identity provider.

### Verify your domain

Adding a domain doesn’t verify that your organization owns it. To verify ownership, an organization admin verifies the domain in **Settings → Access**. After verification, other organizations can’t use that domain.

Domain verification helps prevent people with your company email domain from creating or joining a separate organization. This avoids duplicate-organization sign-in and review confusion.

Verifying a domain doesn’t replace or override your identity provider (IdP) or SSO configuration. It only stops other organizations from adding or claiming the domain.

## SAML single sign-on

SAML SSO gives members access through your identity provider (IdP).

GitBook uses your IdP for member authentication. Organization admins can still sign in with another method. This prevents lockouts after an incorrect SSO configuration.

### Prerequisites <a href="#prerequisites-for-sso-with-gitbook" id="prerequisites-for-sso-with-gitbook"></a>

SAML SSO is available on the Enterprise plan.

* Your company’s identity provider (IdP) must support the **SAML 2.0** standard.
* You must have administrative permission on the IdP.
* You must be an admin of the GitBook organization.

### Set up SAML in GitBook <a href="#setup-on-gitbook" id="setup-on-gitbook"></a>

You must be an [organization admin](../../collaborate/member-management/roles.md#admin) to configure SAML.

To configure SAML:

1. In **Settings → Access → Identity providers**, select **Add identity provider**.
2. Enter a **Name**. Members see this name on the sign-in button.
3. Choose **Okta**, **Entra ID**, or **Other IdP**, then select **Set up**.
4. Choose the **Email domains**. You can select only verified domains.
5. Under **SAML sign-in**, select **Set up**.
6. Copy the **ACS URL**, **Entity ID**, **Name ID format**, and optional **Start URL** into your identity provider.
7. Under “Then paste the details from” your provider, enter the **Single sign-on URL** and **Issuer (entity ID)**. Upload the **X.509 certificate** as a `.cer`, `.cert`, `.crt`, `.key`, or `.pem` file.
8. Select **Save**.

![The Set up SAML sign-in dialog for Okta with the single sign-on URL, issuer, and certificate filled in.](../../.gitbook/assets/09-okta-saml-setup-filled.png)

The setup buttons stay disabled until you choose a verified domain. GitBook shows “Add a verified email domain first.”

SAML sign-in shows **Pending** with “Waiting for the first sign-in.” It shows **Ready** after the first member signs in. To check the setup, select **Test sign-in** in the connection menu.

Below the **Identity providers** table, use the **Login URL** to let your team sign in. Select **Copy** to copy it.

Each connection has a **Default role** and **Default team** for people who join through it. GitBook sets the role when they join and doesn’t update it afterward.

GitBook needs the **NameID** to contain the member’s email address. Use `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress` for the NameID format. Many IdPs offer this format as **EMAIL**.

### Enforce SSO login

**Enforce SSO login** requires members to sign in through SAML. Organization admins can still use other sign-in methods.

The switch is off and disabled until a connection exists. Before you enable it, sign in with SSO to verify the SAML configuration. Until your account is linked to SSO, the panel shows a **Sign in with** button for your provider.

GitBook pauses enforcement and shows a warning in these situations:

* Your plan doesn’t include SAML.
* No connection has an active SAML setup.
* No enabled organization admin has linked their account through SSO.

### Session length

When your identity provider sets a session expiry, a GitBook session started through SAML ends at that time. Members then sign in through the identity provider again. If your identity provider doesn't send an expiry, sessions aren't affected.

### Custom attributes

GitBook reads these custom attributes from the SAML assertion when creating an account.

| Field        | Description                                                                                              |
| ------------ | -------------------------------------------------------------------------------------------------------- |
| `first_name` | `first_name` and `last_name` fields will be combined to produce the display name for the user in GitBook |
| `last_name`  | `first_name` and `last_name` fields will be combined to produce the display name for the user in GitBook |

## ​Creating end-user accounts <a href="#creating-end-user-account" id="creating-end-user-account"></a>

To add members, create accounts for them in your IdP. The first time a new member logs in to GitBook via the IdP, a GitBook account will be created for them via automatic IdP provisioning. The user will have access to organization resources as an organization member.

{% hint style="danger" %}
Setup requires lowercase email addresses. Do not use mixed-case email addresses.‌
{% endhint %}

## ​Removing accounts <a href="#removing-end-user-accounts" id="removing-end-user-accounts"></a>

Removing a member from the IdP will prevent the user from being able to sign in to the corresponding GitBook account, **but will not remove the account from GitBook**. We advise also removing the account from the GitBook organization.

## Controlling access

Once you have set up SAML SSO, the onus is on the IdP to control who can access your GitBook account.

## ​Security notice <a href="#security-notice" id="security-notice"></a>

GitBook never links an existing account to your identity provider on an admin's behalf. Only the account owner can link it, by signing in through your IdP.

If someone already has a GitBook account under the email address your IdP sends, signing in with SAML doesn't add them to your organization automatically. To give them access:

1. Invite them to your organization.
   * If **Enforce SSO** isn't enabled, invite them from **Members** in your organization's settings.
   *   If **Enforce SSO** is enabled, use the `invites` API endpoint with `"sso": true`:

       ```bash
       curl --request POST \
         --url "https://api.gitbook.com/v1/orgs/<org_id>/invites" \
         --header "Authorization: Bearer <your_access_token>" \
         --header "Content-Type: application/json" \
         --data-raw '{ "sso": true, "role": "<role>", "emails": ["<email>"] }'
       ```
2. Ask them to sign in to GitBook with their existing account and open your organization. When GitBook prompts them, they sign in through your IdP, which links their account to your SSO.

The invite adds an existing account as a member straight away. The API response lists it under `failedSSOEmails`, because the account isn't linked to your IdP yet. Accounts created by the invite are linked immediately.

{% hint style="info" %}
A GitBook account can be linked to one organization's SSO at a time. If the account is already linked to another organization, its owner can't open content in an organization that has **Enforce SSO** enabled.
{% endhint %}

Alternatively, the person can delete their existing GitBook account, then sign in to your organization with SAML. GitBook creates a new account and adds it to your organization. Deleting an account removes its access to every other organization.
