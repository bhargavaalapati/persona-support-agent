# Deleting Your Account

We're sorry to see you go. We understand that business requirements, organizational priorities, and platform needs can change over time. If you decide to discontinue using our platform, you may permanently delete your account while maintaining compliance with applicable privacy and data protection regulations such as GDPR, CCPA, and other regional data governance frameworks.

This guide explains the account deletion process, data retention policies, recovery options, and important considerations before initiating deletion.

---

# Important Considerations Before Deleting Your Account

Account deletion is a significant action that affects your entire organization, including users, configurations, integrations, stored data, and historical records.

Before proceeding, we recommend reviewing:

- Active projects and workflows
- User access requirements
- Exported backups
- Compliance obligations
- Integration dependencies
- Historical reporting needs
- Audit and logging requirements

Once permanent deletion occurs, account recovery is no longer possible.

---

# Who Can Delete an Account

For security and governance purposes, only the designated **Account Owner** can authorize and initiate a complete account deletion.

Administrators, Editors, Viewers, and other user roles cannot permanently delete an organization account unless ownership has been explicitly transferred to them.

This restriction helps prevent accidental or unauthorized deletion of organizational data.

---

# Before You Delete Your Account

Prior to initiating deletion, consider completing the following tasks:

## Export Important Data

We strongly recommend exporting any information you may need in the future.

Examples include:

- User records
- Reports
- Analytics data
- Project information
- Configuration settings
- Audit logs
- Integration details
- API usage records

Once the permanent deletion process is completed, this information cannot be recovered.

---

## Notify Team Members

Account deletion affects all users associated with the organization.

Inform team members that:

- Platform access will be removed.
- Integrations will stop functioning.
- Stored resources will become unavailable.
- Authentication services will be disabled.

Proper communication helps avoid unexpected disruptions.

---

## Review Active Integrations

If your organization uses:

- API integrations
- Webhooks
- Single Sign-On (SSO)
- Third-party automation tools
- Reporting platforms

those services may stop functioning once the account enters the deletion process.

Review dependencies before proceeding.

---

# Account Deletion Process

To permanently delete your account:

## Step 1: Verify Ownership

Ensure you are signed in using the Account Owner profile.

Only the Account Owner can access deletion controls.

---

## Step 2: Navigate to the Danger Zone

Open:

**Settings > General > Danger Zone**

The Danger Zone contains sensitive account-level actions including account deletion.

---

## Step 3: Select Delete Account

Click the **Delete Account** option.

A confirmation dialog will appear.

---

## Step 4: Confirm Organization Name

To prevent accidental deletion, you will be asked to type your organization name exactly as it appears in your account settings.

This verification step confirms your intent to proceed.

Example:

```text
Acme Corporation
```

The entered value must match the organization name precisely.

---

## Step 5: Submit the Deletion Request

After successful verification, the deletion request will be submitted.

Your account will immediately enter the soft-delete phase described below.

---

# Understanding the Soft-Delete Phase

To protect customers from accidental deletion, accounts are not permanently erased immediately.

Instead, they enter a **30-day soft-delete period**.

During this phase:

- Account access may be restricted.
- Data remains recoverable.
- Configurations remain preserved.
- User information remains associated with the account.
- Restoration requests can be processed.

The soft-delete period serves as a safety window before irreversible deletion occurs.

---

# Restoring an Account During Soft-Delete

If your organization changes its decision during the 30-day retention period, the account may be restored.

To request restoration:

1. Contact the support team.
2. Provide account identification details.
3. Verify ownership if requested.
4. Submit the restoration request before the 30-day period expires.

After restoration:

- User access can be reinstated.
- Data becomes available again.
- Configurations are preserved.
- Integrations may resume normal operation.

Restoration availability is limited to the soft-delete period.

---

# Permanent Deletion

After the 30-day soft-delete period ends, the account enters permanent deletion processing.

At this stage:

- Recovery is no longer possible.
- Data removal procedures begin.
- Active records are deleted.
- Backup retention processes are executed.
- Platform resources are permanently removed.

This action is irreversible.

---

# Data Removed During Permanent Deletion

Permanent deletion generally includes:

## User Data

- User profiles
- Team memberships
- Access permissions
- Authentication records

---

## Operational Data

- Projects
- Workspaces
- Resources
- Stored content
- Uploaded files

---

## Configuration Data

- Account settings
- Security configurations
- Integration settings
- Webhook configurations
- API credentials

---

## Historical Records

- Activity logs
- Audit records
- Usage history
- Reporting data

---

## Billing Information

Subscription records may be removed according to applicable retention policies and legal requirements.

Certain financial records may be retained where legally required.

---

# Data Retention and Compliance

We are committed to complying with applicable privacy regulations and contractual obligations.

Account deletion processes are designed to support:

- GDPR requirements
- CCPA requirements
- Data minimization principles
- Right-to-erasure requests
- Privacy and security obligations

In certain circumstances, limited information may be retained where required by:

- Applicable law
- Tax regulations
- Fraud prevention requirements
- Security investigations
- Contractual obligations

Such retention is limited to the minimum information necessary to satisfy legal requirements.

---

# What Happens to Team Members

When an organization account is permanently deleted:

- User access is revoked.
- Authentication is disabled.
- Team memberships are removed.
- Organization resources become unavailable.
- Associated permissions are terminated.

Users wishing to continue using the platform must join or create a different organization account.

---

# Impact on Integrations

After deletion:

- API tokens become invalid.
- Webhooks stop delivering events.
- Single Sign-On configurations are removed.
- Connected integrations cease operation.
- Automated workflows fail if they depend on deleted resources.

Organizations should disable or update dependent systems before deletion.

---

# Frequently Asked Questions

## Can I recover my account after permanent deletion?

No. Once the 30-day soft-delete period ends and permanent deletion occurs, the account cannot be restored.

---

## Can an Administrator delete the account?

No. Only the designated Account Owner can authorize account deletion.

---

## Is my data deleted immediately?

No. Accounts first enter a 30-day soft-delete phase during which recovery remains possible.

---

## Should I export my data before deletion?

Yes. Exporting important information is strongly recommended because permanently deleted data cannot be recovered.

---

## What happens to API integrations?

API credentials and integrations are disabled once the account is deleted.

---

## Can I cancel deletion during the soft-delete period?

Yes. Contact support before the 30-day retention window expires to request restoration.

---

# Best Practices Before Account Deletion

To ensure a smooth and compliant account closure process:

1. Export all required data.
2. Notify affected users.
3. Review integration dependencies.
4. Archive important reports.
5. Document configuration settings if needed.
6. Confirm compliance obligations have been satisfied.
7. Verify ownership before initiating deletion.
8. Retain copies of critical records where legally permitted.

Following these steps helps prevent accidental data loss and ensures your organization can transition away from the platform with confidence.

We appreciate the opportunity to have supported your organization and remain available to assist with any questions regarding account deletion, restoration requests, or data export procedures.
