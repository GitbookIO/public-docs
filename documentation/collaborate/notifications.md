---
description: >-
  Receive notifications about new content, updates to your sections or changes
  in visibility
---

# Notifications

Notifications provide updates about the activity on GitBook that comes from sections owned by you or an organization that you are a member of.

You can receive notifications inside the GitBook app and/or via email. We support [several types of notifications](notifications.md#notification-types) which you can disable or enable in your notification settings.

### App notifications

You can find app notifications at the top of the [sidebar](../reference/gitbook-ui.md#the-sidebar).

Within the notifications pop-up, you’ll see two icons in the top-right corner. You can either mark all of your notifications as read, or head to your notification settings to update your preferences.

### Email notifications

Email notifications are enabled by default, and can be disabled in your notifications settings. When enabled, GitBook will send one email per notification type. This will be sent to the email address associated with your personal GitBook account.

These emails will appear to be sent from `no-reply@gitbook.io via sendgrid.net`

#### Possible issues

As with all email delivery, there’s a chance that you might not receive the email. Possible reasons include but are not limited to:

* Our email ends up in your spam folder or is caught by another protection mechanism.
* Emails sent from GitBook to your email address have bounced many times, and therefore further sending has been automatically blocked by our mail service.
* There could be a temporary delivery problem that will resolve on its own.
* A wrong expectation about the notifications you should be receiving.
* A wrong expectation about the email address to which we would be sending the notification.

If you think you might be running into any of these issues, here are some things you can try:

* Check your spam or other protection mechanism and make sure our email address (`no-reply@gitbook.io`) is not blocked on your end.
* Wait it out if you are aware of any temporary issue with your mail provider.
* Check [your settings](https://app.gitbook.com/account/notification) to ensure that you have enabled email notifications for the type of notification you are expecting.
* Make sure you are checking the correct email address. You can see the email address of your personal account in [your account settings](https://app.gitbook.com/account).
* [Contact support](../help/contact-support.md) if all other things fail. If you do, please make sure to include as much information as possible. For example, this might include the email address you expect to receive the notification at, the type of the notification (you can see that in the [settings](https://app.gitbook.com/account/notification)), and the exact details of what you feel should have triggered that notification for you. Please include links to anything relevant, as well.

### Security alerts for admins

Organization admins get an email and an in-app notification when someone changes a critical security setting. Alerts cover changes to:

* Security Assertion Markup Language (SAML) sign-in and SSO enforcement
* Admin roles
* Email domain joining rules and the default member role
* Invite links that grant admin access
* A site’s audience or Git Sync repository

Alerts about a site also go to that site’s admins. Each alert says who made the change and when, so you can review it quickly.

To turn these alerts on or off, use **Critical security setting changed** in your notification settings.

### Notification settings

For both app and email notifications, [you can configure](https://app.gitbook.com/account/notification) which notifications you would like to receive.

#### Notification types

We currently offer notifications for the following areas:

* Sections — comments posted in a section
* Change requests — reviews requested by collaborators
* Comments — replies to your comments
* Mentions — when you’re mentioned in a comment
* Organizations — upgrade requests from collaborators
