# Custom Domain Setup

Custom domains allow organizations to provide a fully branded experience for users by serving platform resources through a domain that they control. Instead of directing users to a generic platform URL, you can configure a branded subdomain such as `portal.yourcompany.com`, `app.yourcompany.com`, or `support.yourcompany.com`.

Using a custom domain improves brand consistency, enhances user trust, and creates a more seamless experience for customers, partners, and internal teams accessing your services.

This guide explains how to configure a custom domain, update DNS settings, verify ownership, and enable automatic SSL certificate provisioning.

---

# Benefits of Custom Domains

Custom domains offer several advantages for organizations that want to provide a professional and branded user experience.

## Brand Consistency

Users interact with a domain associated with your organization rather than a platform-managed URL.

Examples:

- portal.yourcompany.com
- dashboard.yourcompany.com
- support.yourcompany.com

This helps reinforce brand identity across customer-facing experiences.

---

## Improved User Trust

Users are more likely to trust and recognize URLs associated with your organization's domain.

Custom domains help:

- Increase brand credibility
- Reduce confusion
- Improve customer confidence
- Support professional communications

---

## Simplified User Experience

Customers and employees can access services through familiar URLs that align with existing organizational branding standards.

---

## Secure HTTPS Connections

Every verified custom domain is automatically protected using TLS/SSL encryption, ensuring secure communication between users and the platform.

---

# Prerequisites

Before configuring a custom domain, ensure that:

- You own or control the domain.
- You have access to your DNS provider.
- Administrative permissions are available within the platform.
- DNS management permissions are available for the selected domain.

Popular DNS providers include:

- Cloudflare
- Amazon Route 53
- GoDaddy
- Namecheap
- Google Cloud DNS
- Azure DNS
- DigitalOcean DNS

---

# Understanding Custom Domains

A custom domain configuration typically uses a subdomain rather than a root domain.

Examples:

| Custom Domain             | Type      |
| ------------------------- | --------- |
| portal.yourcompany.com    | Subdomain |
| dashboard.yourcompany.com | Subdomain |
| app.yourcompany.com       | Subdomain |

Subdomains are recommended because they simplify DNS configuration and certificate management.

---

# Step 1: Add Your Domain

Begin by registering the custom domain within the platform.

Navigate to:

**Settings > Custom Domains**

Enter your desired subdomain.

Examples:

```text id="8a5x9m"
portal.yourcompany.com
```

```text id="j3s7pq"
dashboard.yourcompany.com
```

```text id="f1k4wb"
app.yourcompany.com
```

After entering the domain, click:

**Add**

The platform will generate DNS configuration instructions required for verification.

---

# Step 2: Configure DNS Records

After adding the domain, log in to your DNS provider and create the required DNS record.

Most configurations require a CNAME record that points your custom domain to our managed infrastructure.

---

## Required DNS Record

Create a CNAME record with the following values:

| Field        | Value                     |
| ------------ | ------------------------- |
| Record Type  | CNAME                     |
| Host/Name    | portal (or chosen prefix) |
| Value/Target | domains.ourplatform.com   |

Example:

```text id="w5d2lp"
Type: CNAME
Host: portal
Target: domains.ourplatform.com
```

This record directs traffic from your custom domain to the platform infrastructure while allowing us to manage routing and SSL certificates automatically.

---

## Example Configurations

If your desired URL is:

```text id="b7h2qs"
portal.yourcompany.com
```

Use:

```text id="x6t9rn"
Host: portal
Target: domains.ourplatform.com
```

If your desired URL is:

```text id="e4v8zc"
app.yourcompany.com
```

Use:

```text id="u2m5ka"
Host: app
Target: domains.ourplatform.com
```

---

# DNS Propagation

After saving the DNS record, changes must propagate across DNS infrastructure worldwide.

Propagation time depends on several factors, including:

- DNS provider
- TTL settings
- Regional DNS caches
- Internet service provider caching

Typical propagation times range from:

**15 to 60 minutes**

However, in some cases propagation may take several hours.

---

# Understanding TTL

TTL (Time To Live) determines how long DNS records are cached by DNS resolvers.

Lower TTL values can help changes propagate more quickly.

Common TTL values include:

| TTL   | Approximate Cache Duration |
| ----- | -------------------------- |
| 300   | 5 minutes                  |
| 900   | 15 minutes                 |
| 3600  | 1 hour                     |
| 86400 | 24 hours                   |

Organizations frequently use lower TTL values when making planned DNS changes.

---

# Step 3: Verify Domain Ownership

After DNS propagation completes:

1. Return to the platform dashboard.
2. Navigate to the Custom Domains section.
3. Locate the newly added domain.
4. Click **Verify**.

The platform will perform several validation checks.

Verification typically confirms:

- DNS record existence
- Correct target configuration
- Domain ownership validation
- Connectivity status

Once verification succeeds, the domain becomes eligible for SSL certificate provisioning.

---

# SSL Certificate Provisioning

To ensure secure HTTPS communication, SSL certificates are automatically issued for verified domains.

The platform uses automated certificate management to simplify deployment and maintenance.

---

## Automatic TLS/SSL Certificates

After successful verification:

- A TLS/SSL certificate is requested automatically.
- HTTPS is enabled.
- Certificate installation is performed automatically.
- Renewal management is handled automatically.

No manual certificate purchase or installation is required.

---

## Let's Encrypt Integration

The platform automatically provisions certificates using Let's Encrypt.

Benefits include:

- Industry-standard encryption
- Automated issuance
- Automatic renewals
- No additional cost
- Trusted browser compatibility

Organizations do not need to separately manage certificate expiration dates.

---

## Automatic Certificate Renewals

SSL certificates are monitored continuously and renewed automatically before expiration.

This eliminates the need for:

- Manual certificate updates
- Downtime caused by expired certificates
- Ongoing certificate management tasks

---

# Verification Statuses

During setup, the custom domain may display one of several statuses.

## Pending Verification

The DNS record has not yet been detected.

Common causes:

- DNS propagation still in progress
- Incorrect DNS values
- Cached DNS records

---

## Verifying

The platform is actively validating the domain configuration.

No action is typically required.

---

## SSL Provisioning

DNS verification has succeeded and certificate issuance is underway.

This process usually completes within a few minutes.

---

## Active

The domain has been successfully configured and HTTPS is fully operational.

Users can begin accessing the platform through the custom URL.

---

## Verification Failed

The platform could not validate the DNS configuration.

Review:

- Host value
- Target value
- DNS record type
- Domain spelling
- DNS propagation status

---

# Troubleshooting

## Domain Cannot Be Verified

Verify that:

- The CNAME record exists.
- The target value is correct.
- DNS changes have propagated.
- No conflicting DNS records exist.

---

## SSL Certificate Is Not Issued

Possible causes include:

- DNS verification failure
- Recent DNS changes
- Propagation delays
- Invalid CNAME configuration

Wait for propagation to complete and retry verification.

---

## HTTPS Shows Security Warnings

Check:

- Certificate provisioning status
- DNS configuration
- Browser cache

New certificates may require several minutes to become available globally.

---

## Domain Redirects Incorrectly

Review:

- DNS records
- Existing forwarding rules
- Reverse proxy configurations
- CDN settings

Conflicting configurations may interfere with proper routing.

---

# Security Best Practices

For optimal security:

- Use HTTPS exclusively.
- Monitor DNS changes regularly.
- Restrict DNS management access.
- Enable Multi-Factor Authentication for domain registrar accounts.
- Review DNS records periodically.
- Maintain accurate domain ownership information.

Protecting domain administration accounts is critical because DNS controls how users access your services.

---

# Frequently Asked Questions

## Can I use my root domain instead of a subdomain?

Subdomains are strongly recommended because they simplify configuration and certificate management.

---

## How long does DNS propagation take?

Most DNS changes propagate within 15 to 60 minutes, although some environments may require additional time.

---

## Do I need to purchase an SSL certificate?

No. SSL certificates are automatically provisioned and managed at no additional cost.

---

## What certificate provider is used?

The platform automatically provisions certificates through Let's Encrypt.

---

## Will SSL certificates renew automatically?

Yes. Certificate renewals are fully automated and managed by the platform.

---

## Can I use Cloudflare, Route 53, or GoDaddy?

Yes. Any DNS provider that supports standard CNAME records can typically be used.

---

# Best Practices

For the smoothest deployment experience:

1. Use a dedicated subdomain.
2. Verify DNS records carefully.
3. Allow adequate time for propagation.
4. Test the domain after activation.
5. Monitor SSL status during initial setup.
6. Restrict DNS administration access.
7. Maintain accurate ownership records.

Following these recommendations will help ensure a secure, reliable, and professional custom domain deployment that delivers a seamless branded experience for your users.
