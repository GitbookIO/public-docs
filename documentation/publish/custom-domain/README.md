---
description: Set a custom domain for your docs sites
---

# Set a custom domain

{% hint style="warning" %}
This page shows how to configure a custom domain and subdomain. If you would like to configure a custom subdirectory (such as `example.com/docs`), see the [setting-a-custom-subdirectory](setting-a-custom-subdirectory/ "mention") page.
{% endhint %}

By default, your sites are accessible on a `[subdomain].gitbook.io` domain.

You can customize this by setting a custom domain, meaning your audience can access your documentation on a chosen domain.

{% stepper %}
{% step %}
#### Choose a subdomain

When choosing a subdomain, you can either use `www` or a custom one. Some commonly used subdomains are:

* `docs.example.com`
* `help.example.com`
* `developers.example.com`
{% endstep %}

{% step %}
#### Initiate the custom domain setup

Navigate to the site for which you want to set the custom domain. Click **Settings**, then choose **Set up a custom domain**.

From here, you'll see a window where you can enter the custom domain you chose in the first step. Type it out and click **Next**.
{% endstep %}

{% step %}
#### Configure the DNS

At this stage, you'll see a window with three fields: **Type, Name, Target.**

Those are the details you'll use to set your custom domain in your DNS provider. This is done _outside_ GitBook, in the provider you are using for your domain.

Copy the contents of the **Name** and **Target** fields to use in your DNS provider. Each provider is different, so when in doubt, check directly with them how to add this record. You should be able to pick the **Type** of record from a list in your provider.

After adding the record, it might take some time for the changes to propagate. We recommend **waiting at least 1 hour** before moving to the next step. Click **Next** when you are ready.

If you use Cloudflare, set the CNAME to **DNS only** for the simplest setup. If you need Cloudflare's proxy, leave the CNAME **Proxied** and complete the ownership check in the next step.
{% endstep %}

{% step %}
#### Finalize your setup

Once your DNS changes have propagated, GitBook checks your domain and configures its SSL certificate.

If GitBook shows **Verify domain ownership** for your Cloudflare-proxied domain:

1. In Cloudflare, open **DNS** for your domain and add a **TXT** record. Copy the name and value exactly as shown in GitBook.
2. Return to GitBook and select **Check again**. If the record is still propagating, wait a few minutes and try again.
3. After your domain goes live, you can remove the TXT record. Keep the CNAME in place.

Once done, you'll receive a notification and can click **Finish**. You can also close the window if you need, and we'll send you a notification once the process is done on our side.
{% endstep %}
{% endstepper %}

### Change or update your custom domain

To change the custom domain for a site, open the site's **Settings** in the site sidebar and click **Domain and URL**. You can remove the current domain and add a new one, or edit the existing configuration.

Remember to update the DNS settings with your domain provider to point to the new GitBook configuration — the process is the same as the initial setup, with a CNAME record pointing to the value GitBook provides.

### Troubleshooting

Setting up a custom domain can occasionally run into obstacles. Below, we outline frequent problems encountered during this process and provide detailed solutions to each of them.

<details>

<summary>My custom subdomain isn't working.</summary>

Custom domain issues are usually DNS-related. Check your DNS configuration:

1. Verify you created a **CNAME record** (not an A record) pointing to the value GitBook provided.
2. Ensure you're using the subdomain format (`docs.yoursite.com` or `www.yoursite.com`).
3. If the CNAME is **Proxied** in Cloudflare, add the TXT record from the **Verify domain ownership** prompt or switch the CNAME to **DNS only**.

Common DNS issues:

* **Conflicting records** — remove any existing A, AAAA, or other records for the same subdomain.
* **TTL delays** — DNS changes can take up to 48 hours to propagate globally.
* **CAA records** — if you have CAA records, add `0 issue "pki.goog"` to allow GitBook's SSL certificates.

To test your setup, use a DNS lookup tool like [WhatsMyDNS](https://www.whatsmydns.net/#CNAME) to verify your CNAME record points to the correct GitBook address. If issues persist after 48 hours, contact support with your domain name and the CNAME value GitBook provided.

</details>

<details>

<summary>SSL error: an error occurred when provisioning your SSL certificate.</summary>

When a custom domain is set for your organization, group, or section, we set up an SSL certificate on our end so that your documentation will load securely, over HTTPS.\
\
This happens automatically when you set your custom domain — you do not need to purchase or configure an SSL certificate.

Occasionally errors occur at this stage, usually when the CNAME record for the custom domain hasn't propagated.

In these cases, we recommend the following:

1. Check that your CNAME record is set up correctly.\
   Please review our page about configuring DNS to help you with this.\
   If the CNAME record is incorrect, we won't be able to configure the SSL certificate and complete the custom domain setup.
2. Allow _**at least one hour**_ between configuring the CNAME record and finalizing the custom domain setup.
3. Verify if the CNAME has propagated. You can try using a third-party DNS lookup tool, such as [WhatsMyDNS](https://www.whatsmydns.net/), to find out what the servers believe to be correct for your correct CNAME record.
4. If the CNAME is proxied through Cloudflare, complete the TXT ownership check in GitBook before certificate setup can finish.

</details>

<details>

<summary>Domain already connected error: your subdomain is already configured for different content.</summary>

A custom domain assigned to a site must be unique. Attempting to use the same custom domain in more than one location will result in an error.

If this happens, you can click the link within the error message to look at the content the custom domain is already connected to. This may help you to decide what to do next.

It’s also possible that you might not have access to the content — if that’s the case, contact the support team and they can help you with your next steps.

The solution to this error will always be one of two things, however:

1. Choose a different custom domain; or
2. Disconnect the custom domain from the content it is already connected to, then reconnect it to the new content.

</details>
