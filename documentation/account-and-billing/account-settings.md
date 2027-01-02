---
description: View and manage the settings for your personal GitBook account
---

# Personal settings

You can manage your login details, third-party login options, GitBook subdomain, interface theme, notifications, integrations and API access tokens.

<figure><img src="../.gitbook/assets/22_01_06_account_settings@2x.png" alt="A GitBook screenshot showing the personal settings page"><figcaption><p>Your personal settings page.</p></figcaption></figure>

### How to access your personal account settings

Go back to your organization **Home** and click **Settings**, under **Organization** in the sidebar. Account and organization settings share one screen, grouped into **Account** and **Organization** in the left-hand sidebar. Your personal settings live under **Account**. Click **Back to app** to return to your content.

<details>

<summary>General</summary>

**Your profile**

You can update your profile picture and your full name.

**Login details**

You can update the email address and password used to log into your GitBook account. **Note:** if you created your account on or after October 9th 2021, your account does not have a password and you’ll instead use a magic link to sign in.

New passwords must be at least 16 characters and can’t be one that has appeared in a known data breach.

**Third-party login**

You can also use your Google and/or GitHub credentials to log into GitBook.

**Publishing**

Each published GitBook section that lives within your personal library will have a domain in two parts:

1. `[something].gitbook.io` (this is the GitBook subdomain)
2. `/[spaceURL]` (this is set within the settings for the section itself)

You can update the GitBook subdomain here, as well as the default content, which is the section that visitors will see if they navigate to your GitBook subdomain directly.

**Preferences**

You can choose your preferred interface theme — dark, light, or matching your system preference. **Note:** this setting only affects your experience when logged into the GitBook app, and will not affect your published content in any way.

**Troubleshooting**

Optionally, you can enable the recording of advanced logs. These advanced logs help our team to more effectively troubleshoot issues.

**Account actions**

From this section you can sign out, sign out everywhere, or delete your account. **Sign out everywhere** signs you out of every device, deletes your API tokens, and revokes access for the apps you authorized. **Note: there is no turning back if you delete your account.** All associated data will be deleted as well.

</details>

<details>

<summary>Notifications</summary>

GitBook can provide you with two types of [notifications](../collaborate/notifications.md) — email notifications, and in-app notifications. From this settings screen you can decide which kinds of notifications you would like to receive when different events happen.

</details>

<details>

<summary>Organizations</summary>

Your personal account could be a member of any number of organizations, and this tab can be considered a shortcut to the [organization settings page](organization-settings.md) for each organization. You can also create a new organization from this page.

</details>

<details>

<summary>Developer tools</summary>

On this page you can manage and create personal access tokens for the [GitBook API](https://developer.gitbook.com/).

**Create a token**

1. Click **Create new API token**.
2. Enter a **Label** so you can recognize the token later.
3. Choose its **Access**: **Read & write** (the default) or **Read only**. Choose read only unless the token needs to make changes.
4. Choose an **Expiration**: 7, 30, 60, or 90 days, a **Custom** date, or **No expiration**. New tokens expire after 90 days by default.
5. Optionally, click **Add rule** under **IP restrictions**, choose **Allow** or **Deny**, and enter an IP address or CIDR range. [Learn more about IP restrictions](../../developers/gitbook-api/authentication.md#restrict-a-token-by-ip-address).
6. Create the token and store it somewhere secure.

If you choose **No expiration**, GitBook warns you that the token will never expire, and that anyone who obtains it keeps access until you delete it. Set an expiration date unless you have a strong reason not to, such as a long-running integration that’s hard to update.

GitBook sends you an email and an in-app notification before one of your tokens expires. To change this, use the **Personal API token expiration** setting in **Notifications**. You can also set an expiration date through the API with the `expiresAt` field.

**Manage your tokens**

The **API Access Tokens** tab lists your tokens with their **Label**, **Access**, **Created**, **Last used**, and **Expires** dates. Use **Last used** to spot tokens nobody uses anymore. Open a token’s **⋯** menu to choose **Details**, **Rename**, **Rotate**, or **Delete**.

**Details** shows a token’s dates, status (active, expired, or revoked), access, and IP restrictions. You can’t change a token’s access or IP restrictions after you create it. To change them, delete the token and create a new one.

**Rotate a token**

Choose **Rotate** to replace a token’s secret. Set a new **Expiration** if you want one, then choose how long to keep the current secret working: **Now**, **1 hour**, or **24 hours** (the default). A grace period gives you time to update your integrations. The current secret stays in your token list until it expires, and you can delete it to stop it sooner. If you suspect a token has leaked, choose **Now**.

**Authorized apps**

The **Authorized apps** tab lists the apps and AI agents you’ve approved, with when you approved each one. You can revoke an app’s access from this tab.

</details>

### **How can I reset my password?**

Accounts created after October 10, 2021, don’t have a password. Request a magic link to sign in:

1. Visit [https://app.gitbook.com](https://app.gitbook.com)
2. Enter the email address associated with the personal account you signed up for
3. Click **continue**
4. Click **send a link** (make sure you check your spam folder)

If you _do_ want to reset your password:

1. Visit [https://app.gitbook.com](https://app.gitbook.com)
2. Follow the **forgot your password?** link at the bottom of the page
3. Enter the email address associated with the personal account you signed up for
4. Click **send a link** (make sure you check your spam folder)

### Sign in with a passkey

You can sign in to GitBook with a passkey. On the first sign-in screen, choose to sign in with a passkey, without entering your email.

To add a passkey, open your account settings and click **Add passkey** under **Login** → **Passkeys**. You can rename and delete passkeys there too, and choose where to save a new one. GitBook also uses a passkey to confirm it’s you. Adding a passkey requires a verified email address.

### Two-step authentication recovery codes

When you turn on two-step authentication, GitBook generates recovery codes. If you lose access to your authenticator app, sign in with a recovery code and confirm by email. To generate new recovery codes, open your account settings.

### Troubleshooting sign-in

#### Account protection and sign-in recovery

**Account disabled by administrator** — GitBook automatically blocks accounts exhibiting suspicious behavior to prevent spam and scam accounts. If you believe your account was blocked unfairly, contact support; unblocking requests are assessed case by case.

GitBook uses protections against spam and fraudulent publishing. The examples here are representative, not exhaustive. We don't publish detection rules or thresholds.

The following patterns can result in an automatic block:

* Don't share an account. Invite each collaborator as an individual member and assign the appropriate role.
* Don't rapidly create multiple docs sites or organizations.
* Avoid automation that could appear suspicious.
* Don't frequently switch VPN servers during account or organization activity.

**Sign-up email addresses**

Email addresses containing more than three dots are blocked to prevent spam. If sign-up is rejected for this reason, use a different eligible email address.

After creating your account, use the supported email and linking options in **Login details**. Don't create or share accounts to work around this restriction. GitBook might not link every alternative email address.

**Recovering from a block or rejected sign-up**

If the guidance above doesn't resolve an account block or rejected sign-up, take these steps:

1. Contact [contact-support.md](../help/contact-support.md "mention").
2. Include the account email and a concise description of the activity or error.
3. Ask Support to review your eligibility. Support may unblock an account case by case.

**The link to join an organization isn't working** — an `auth/invalid-email` error means the email address invited to the organization doesn't match the email of the signed-in GitBook account. Ask the person who invited you which address they used, or ask them to invite a different one.

**Error: auth/expired-action-code** — the sign-in or invitation link has passed its validity period. Generate a new link, or ask the sender for a fresh one.

**Error: auth/email-already-in-use** — the GitHub account you're signing in with is already linked to a different GitBook account. See [Potential duplicated accounts](../docs-as-code/git-sync/troubleshooting.md#potential-duplicated-accounts-when-signing-in) for the steps to identify and unlink it.
