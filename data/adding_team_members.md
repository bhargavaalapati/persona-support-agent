# Adding Team Members and RBAC

Collaboration is a core component of the platform. Organizations can invite team members, assign appropriate permissions, and manage access through a comprehensive Role-Based Access Control (RBAC) system. RBAC helps ensure that users only have access to the resources and capabilities necessary for their responsibilities, supporting the principle of least privilege and reducing security risks.

This guide explains how to invite users, assign roles, manage permissions, and follow access management best practices.

---

# What Is Role-Based Access Control (RBAC)?

Role-Based Access Control (RBAC) is a security model that assigns permissions based on predefined roles rather than granting permissions directly to individual users.

Instead of configuring access separately for each person, administrators assign users to roles that contain specific permission sets.

Benefits of RBAC include:

- Simplified user management
- Improved security controls
- Reduced risk of excessive permissions
- Faster onboarding and offboarding
- Better compliance and audit readiness
- Consistent access policies across teams

By implementing RBAC, organizations can maintain tighter control over who can access sensitive resources and perform administrative actions.

---

# Inviting Team Members

Authorized administrators can invite new users directly from the Team Management section.

## Prerequisites

Before inviting a user, ensure that:

- You have sufficient permissions to manage team members.
- The user's corporate email address is available.
- An appropriate role has been identified.
- Available user licenses or seats remain under your subscription plan.

---

## How to Invite Users

Follow these steps to add a new team member.

### Step 1: Open Team Management

Navigate to:

**Settings > Team Management**

This section displays current users, pending invitations, assigned roles, and access status.

---

### Step 2: Select Invite Member

Click the **Invite Member** button.

A user invitation form will appear.

---

### Step 3: Enter User Information

Provide the user's corporate email address.

Example:

```id="8gsk8r"
jane.doe@company.com
```

It is recommended to use business-managed email addresses whenever possible to support security and account recovery processes.

---

### Step 4: Select a Role

Choose the appropriate role from the available role list.

Carefully review role permissions before assigning access.

The selected role determines what the user can view, modify, create, or administer within the platform.

---

### Step 5: Send the Invitation

Click **Send Invitation**.

The user will receive an email containing instructions for accessing the platform.

Pending invitations remain visible in Team Management until accepted or revoked.

---

# Invitation Lifecycle

User invitations generally move through several stages.

## Pending

The invitation has been sent but has not yet been accepted.

## Accepted

The user has completed registration or authentication and can access the platform according to assigned permissions.

## Expired

The invitation link is no longer valid and must be resent.

## Revoked

An administrator has canceled the invitation before acceptance.

---

# Standard Roles

The platform includes several predefined roles designed to support common organizational needs.

---

# Admin Role

The Admin role provides the highest level of access available within the platform.

Admins can manage both operational and administrative functions.

## Typical Permissions

- Manage team members
- Invite and remove users
- Configure integrations
- Access billing information
- Manage subscriptions
- Configure security settings
- Manage API credentials
- Access all operational resources
- View reports and analytics
- Configure authentication settings
- Manage Single Sign-On (SSO)

## Recommended Users

Admin access should be limited to trusted personnel such as:

- System administrators
- IT managers
- Platform owners
- Department leaders

Because Admin permissions grant extensive control, organizations should minimize the number of users assigned this role.

---

# Editor Role

Editors can actively work within the platform but cannot perform sensitive administrative actions.

This role is intended for users who need to create and manage operational resources.

## Typical Permissions

- Create resources
- Edit resources
- Update configurations
- Delete operational assets
- Execute workflows
- Manage project-related data
- Access dashboards and reports

## Restricted Actions

Editors cannot:

- Access billing settings
- Modify subscription plans
- Manage team members
- Configure organization-wide security settings
- Manage authentication providers

## Recommended Users

Common Editor users include:

- Operations teams
- Project managers
- Analysts
- Product teams
- Technical contributors

---

# Viewer Role

The Viewer role provides read-only access to platform resources.

Viewers can monitor information without making modifications.

## Typical Permissions

- View dashboards
- Review reports
- Access logs
- Monitor activity
- Review analytics
- View project information

## Restricted Actions

Viewers cannot:

- Create resources
- Edit resources
- Delete resources
- Modify settings
- Manage users
- Configure integrations
- Access billing administration

## Recommended Users

Common Viewer users include:

- Executives
- Auditors
- Compliance personnel
- Stakeholders
- External reviewers

---

# Principle of Least Privilege

Organizations should assign the lowest level of access necessary for users to perform their responsibilities.

Examples:

- Reporting users should receive Viewer access.
- Operational contributors should receive Editor access.
- Only administrators should receive Admin permissions.

Following least-privilege principles helps reduce:

- Accidental changes
- Security incidents
- Unauthorized access
- Compliance risks

---

# Managing Existing Team Members

Administrators can manage users after they join the platform.

Common actions include:

- Changing roles
- Resetting invitations
- Revoking access
- Deactivating accounts
- Reviewing user activity
- Updating user information

Most management functions are available through:

**Settings > Team Management**

---

# Changing User Roles

As responsibilities change, administrators may update role assignments.

When modifying roles:

1. Open Team Management.
2. Locate the user.
3. Select Edit Permissions.
4. Choose a new role.
5. Save the changes.

Permission updates typically take effect immediately.

---

# Removing Team Members

When a user no longer requires access:

1. Open Team Management.
2. Select the user account.
3. Choose Remove Member or Deactivate User.
4. Confirm the action.

Removing unused accounts is an important security best practice.

---

# Security Recommendations

To maintain a secure environment:

- Review user access regularly.
- Remove inactive users promptly.
- Limit Admin assignments.
- Use corporate-managed email accounts.
- Enable Single Sign-On when available.
- Enforce Multi-Factor Authentication (MFA).
- Monitor user activity logs.
- Conduct periodic access reviews.

---

# Common Issues

## Invitation Email Not Received

If a user does not receive the invitation:

- Verify the email address.
- Check spam or junk folders.
- Confirm organizational email filtering policies.
- Resend the invitation.

---

## User Cannot Access Expected Features

Verify:

- Assigned role
- Active account status
- Team membership
- Subscription plan limitations

Role restrictions are the most common cause of missing functionality.

---

## User Accepted Invitation but Cannot Log In

Check:

- Authentication method configuration
- Single Sign-On settings
- Email verification requirements
- Account activation status

---

# Frequently Asked Questions

## Can I invite users from outside my organization?

This depends on your organization's security policies and account configuration.

## Can users have multiple roles?

Most accounts are assigned a single primary role at a time unless custom role configurations are enabled.

## Can I change a user's role later?

Yes. Administrators can update role assignments through Team Management.

## Do pending invitations consume licenses?

This depends on your subscription configuration and licensing model.

## What happens when a user is removed?

The user loses platform access, but historical actions and audit records typically remain associated with their account.

---

# Access Management Best Practices

For effective team administration:

1. Assign permissions based on job responsibilities.
2. Follow least-privilege principles.
3. Review access regularly.
4. Remove unused accounts promptly.
5. Enable SSO and MFA where possible.
6. Audit administrative permissions frequently.
7. Document internal access policies.

Proper RBAC implementation helps organizations scale securely while maintaining operational efficiency and strong governance controls.
