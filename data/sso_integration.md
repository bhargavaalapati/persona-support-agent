# Single Sign-On (SSO) Integration

Single Sign-On (SSO) enables users to authenticate through a centralized Identity Provider (IdP) rather than maintaining separate credentials for each application. By integrating your organization's identity management system with our platform, you can simplify user access, improve security, strengthen compliance controls, and reduce administrative overhead.

Our platform supports both **SAML 2.0** and **OpenID Connect (OIDC)** authentication standards, allowing organizations to integrate with a wide range of enterprise identity providers and access management solutions.

---

# Benefits of SSO Integration

Organizations implementing Single Sign-On can take advantage of several operational and security benefits.

## Centralized Authentication

Users can access the platform using their existing corporate credentials without managing additional usernames or passwords.

Benefits include:

- Reduced password fatigue
- Improved user experience
- Faster onboarding
- Simplified access management

---

## Enhanced Security

SSO helps organizations enforce centralized security policies across applications.

Common security controls include:

- Multi-Factor Authentication (MFA)
- Password complexity policies
- Conditional access rules
- Device compliance checks
- Geographic access restrictions

These controls are managed directly through the Identity Provider.

---

## Simplified User Management

Administrators can manage authentication from a single location.

This reduces the need to:

- Reset passwords manually
- Create duplicate user accounts
- Maintain separate credential stores
- Perform repetitive access administration tasks

---

## Improved Compliance

Many organizations use SSO as part of their compliance and governance strategy.

Centralized authentication supports:

- Audit logging
- User lifecycle management
- Access reviews
- Security monitoring
- Regulatory compliance requirements

---

# Supported Authentication Protocols

Our platform currently supports the following authentication protocols.

## SAML 2.0

Security Assertion Markup Language (SAML) is a widely adopted enterprise authentication standard that enables secure identity federation between organizations and applications.

SAML-based integrations are commonly used by:

- Large enterprises
- Educational institutions
- Government organizations
- Regulated industries

SAML authentication uses signed assertions exchanged between the Identity Provider and our platform.

---

## OpenID Connect (OIDC)

OpenID Connect is a modern authentication protocol built on top of OAuth 2.0.

OIDC provides:

- Simplified implementation
- Token-based authentication
- Enhanced support for cloud-native environments
- Improved developer experience

OIDC is frequently used by organizations leveraging modern cloud identity solutions.

---

# Supported Identity Providers

We officially support and maintain configuration documentation for the following Identity Providers.

## Okta

Okta is a cloud-based identity and access management platform that supports both SAML and OpenID Connect integrations.

Common features include:

- Multi-factor authentication
- Lifecycle management
- Conditional access policies
- Application provisioning

---

## Microsoft Entra ID (Azure AD)

Microsoft Entra ID, formerly Azure Active Directory, provides enterprise-grade identity management and supports both SAML and OIDC integrations.

Organizations using Microsoft 365 commonly choose Entra ID for authentication and access control.

---

## Google Workspace

Google Workspace supports SAML-based authentication for enterprise applications and allows organizations to use Google-managed identities for platform access.

---

## OneLogin

OneLogin provides centralized authentication, identity management, and access control capabilities for businesses of various sizes.

Supported integrations include:

- SAML 2.0
- OpenID Connect
- Multi-factor authentication
- Directory synchronization

---

# Prerequisites

Before configuring SSO, ensure the following requirements are met:

- Administrative access to the platform.
- Administrative access to the Identity Provider.
- SAML or OIDC support enabled in your subscription plan.
- Access to required IdP configuration information.
- Ability to test authentication using a non-production account.

Proper planning helps minimize authentication disruptions during deployment.

---

# Configuration Overview

The SSO setup process establishes trust between your Identity Provider and our platform.

The configuration typically involves:

1. Creating an application in your IdP.
2. Configuring authentication settings.
3. Exchanging metadata or endpoint information.
4. Mapping user attributes.
5. Testing authentication.
6. Enabling SSO for users.

---

# Setup Instructions

## Step 1: Access SSO Settings

Sign in as an administrator and navigate to:

**Settings > Security > SSO**

This section contains all configuration options related to enterprise authentication.

---

## Step 2: Select an Authentication Protocol

Choose the protocol that matches your Identity Provider configuration.

Available options include:

- SAML 2.0
- OpenID Connect (OIDC)

The required configuration fields will update based on your selection.

---

## Step 3: Configure Identity Provider Information

You can configure your Identity Provider using one of two methods.

### Option A: Metadata URL

Provide your IdP Metadata URL.

The platform will automatically retrieve and configure required settings, including:

- Entity ID
- Authentication endpoints
- Certificates
- Signing information

This is the recommended approach whenever supported by your Identity Provider.

---

### Option B: Manual Configuration

If metadata URLs are unavailable, manually enter:

- Entity ID
- Single Sign-On URL
- x.509 Certificate

Ensure all values exactly match those configured in your Identity Provider.

Incorrect configuration may prevent successful authentication.

---

## Step 4: Configure User Attribute Mapping

Most Identity Providers transmit user information through claims or attributes.

Common mappings include:

| Platform Field | Typical IdP Attribute |
| -------------- | --------------------- |
| Email Address  | email                 |
| First Name     | givenName             |
| Last Name      | surname               |
| Display Name   | displayName           |
| User ID        | nameID or sub         |

Attribute names may vary depending on the Identity Provider.

---

## Step 5: Enable Just-In-Time (JIT) Provisioning

Just-In-Time (JIT) Provisioning automatically creates user accounts during their first successful authentication.

Benefits include:

- Reduced administrative effort
- Faster onboarding
- Automatic account creation
- Elimination of manual user invitations

When enabled:

1. User authenticates through the Identity Provider.
2. Platform checks for an existing account.
3. New account is created automatically if necessary.
4. User gains immediate access.

Organizations should review role assignment and provisioning policies before enabling JIT.

---

## Step 6: Save Configuration

After completing all required fields:

1. Review configuration values.
2. Verify certificates and endpoints.
3. Save the SSO configuration.

The platform will validate required settings before activation.

---

## Step 7: Test Authentication

Before rolling out SSO organization-wide, test the configuration using an isolated browser session.

Recommended testing method:

- Open an incognito or private browsing window.
- Navigate to the login page.
- Initiate SSO authentication.
- Complete the login process.
- Verify user creation and attribute mapping.

Testing helps identify configuration issues before impacting production users.

---

# Security Best Practices

For maximum security, consider implementing the following recommendations.

## Enable Multi-Factor Authentication

Require MFA through your Identity Provider whenever possible.

This adds an additional security layer beyond passwords.

---

## Restrict Administrative Access

Apply stricter authentication policies for privileged accounts.

Examples include:

- MFA enforcement
- Device restrictions
- Conditional access rules

---

## Monitor Authentication Logs

Review authentication activity regularly to identify:

- Failed login attempts
- Unusual sign-in locations
- Suspicious access patterns
- Provisioning errors

---

## Rotate Certificates Before Expiration

SAML certificates eventually expire.

Maintain a certificate rotation process to avoid authentication interruptions.

---

# Troubleshooting Common Issues

## Users Cannot Log In

Verify:

- Entity ID configuration
- SSO URL settings
- Certificate validity
- User assignments within the Identity Provider

---

## Metadata Import Fails

Check:

- Metadata URL accessibility
- Certificate validity
- Network restrictions
- Formatting issues

---

## User Attributes Are Missing

Review attribute mappings within both:

- Identity Provider configuration
- Platform SSO settings

Missing attributes may prevent account creation or user identification.

---

## Infinite Authentication Loops

Authentication loops are often caused by:

- Incorrect callback URLs
- Invalid redirect URIs
- Session configuration issues
- Browser cookie restrictions

---

# Frequently Asked Questions

## Can I use both SAML and OIDC?

Only one authentication protocol is typically active for a specific SSO configuration at a time.

---

## Do users still need platform passwords?

No. Users authenticate through the configured Identity Provider rather than maintaining separate platform credentials.

---

## What happens if the Identity Provider is unavailable?

Users may be unable to authenticate until the Identity Provider becomes available again unless alternative authentication methods have been configured.

---

## Can existing users be linked to SSO accounts?

Yes. Existing accounts are typically matched using configured identifiers such as email addresses.

---

## Does JIT provisioning create accounts automatically?

Yes. When enabled, user accounts can be created automatically during the first successful login.

---

# Deployment Recommendations

For the smoothest implementation experience:

1. Test using a small pilot group.
2. Verify attribute mappings.
3. Enable MFA before rollout.
4. Document recovery procedures.
5. Maintain at least one emergency administrator account.
6. Test certificate renewal procedures.
7. Monitor authentication logs after deployment.

Following these recommendations can help ensure a secure, reliable, and scalable Single Sign-On deployment for your organization.
