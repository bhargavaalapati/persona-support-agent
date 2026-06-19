# SLA Uptime Guarantees

We understand that our customers rely on the platform to support critical business operations, customer-facing services, internal workflows, and data-driven decision-making. To support these requirements, we are committed to maintaining a highly available and reliable service infrastructure.

Our Enterprise Service Level Agreement (SLA) includes a guaranteed **99.9% uptime commitment per calendar month** for covered services. This commitment reflects our ongoing investment in infrastructure resilience, proactive monitoring, incident response processes, and operational excellence.

---

# Overview

The Enterprise SLA establishes measurable service availability targets and defines the remedies available to eligible customers if those targets are not met.

This SLA applies to covered production services operated by our platform and is intended to provide transparency regarding service performance expectations.

The SLA includes:

- Monthly uptime commitments
- Uptime calculation methodology
- Scheduled maintenance exclusions
- Service credit eligibility
- Credit request procedures
- Customer responsibilities
- Incident reporting guidelines

---

# Enterprise Uptime Commitment

Enterprise customers are covered by a monthly uptime guarantee of:

**99.9% uptime per calendar month**

This uptime target applies to the availability of the platform's core production services and reflects the percentage of time those services are accessible and functioning as intended during a given calendar month.

A 99.9% uptime target allows for a limited amount of unplanned downtime while maintaining a high level of service reliability.

Approximate downtime equivalents:

| Uptime Percentage | Maximum Downtime Per Month |
| ----------------- | -------------------------- |
| 99.9%             | Approximately 43.8 minutes |
| 99.5%             | Approximately 3.6 hours    |
| 99.0%             | Approximately 7.3 hours    |

These values are provided for illustrative purposes and may vary slightly depending on the number of days in a particular month.

---

# Covered Services

The uptime commitment generally applies to the following production services:

- Core API endpoints
- Web application dashboard
- Authentication services
- Customer-facing platform functionality
- Essential account management services

Availability measurements are based on the operational status of these core services.

Some auxiliary or optional services may not be covered under the standard uptime calculation unless specifically included in a contractual agreement.

---

# Calculating Uptime

Uptime is measured using external, independent monitoring systems that continuously evaluate service availability from multiple geographic locations.

Monitoring systems perform regular checks against core platform components and record service availability throughout the month.

The standard uptime calculation is:

```
Uptime Percentage =
(Total Time - Unplanned Downtime) / Total Time × 100
```

Where:

- Total Time refers to the total number of minutes in the calendar month.
- Unplanned Downtime refers to verified service interruptions affecting covered services.
- Scheduled maintenance windows are excluded from calculations.

This methodology ensures objective and consistent measurement of service performance.

---

# Scheduled Maintenance Exclusions

To maintain platform security, performance, and reliability, occasional maintenance activities may be required.

Scheduled maintenance does not count toward downtime calculations when the following conditions are met:

- Customers receive advance notice.
- Maintenance is announced at least 48 hours before the event.
- Maintenance is conducted within the communicated maintenance window.
- Work is necessary for platform improvements, security updates, infrastructure upgrades, or operational maintenance.

Whenever possible, maintenance activities are scheduled during periods of lower platform usage to minimize customer impact.

Customers may receive maintenance notifications through:

- Email communications
- Administrative notifications
- Status page announcements
- Customer success communications

---

# Downtime Exclusions

The following situations may be excluded from uptime calculations:

- Scheduled maintenance windows
- Customer-controlled configuration errors
- Third-party service provider failures outside our control
- Customer network connectivity issues
- Internet service provider outages
- Force majeure events
- Security incidents caused by customer systems
- Unsupported software or integration issues

These exclusions help ensure uptime measurements accurately reflect platform service availability.

---

# Incident Detection and Response

Our operational teams continuously monitor service health using automated monitoring, alerting, and observability systems.

When an incident is detected, teams may:

1. Identify affected systems.
2. Assess customer impact.
3. Mitigate service disruptions.
4. Restore normal operations.
5. Conduct post-incident reviews.
6. Implement preventive improvements.

Major incidents are communicated through appropriate customer communication channels whenever applicable.

---

# Service Credits

If monthly uptime falls below the Enterprise SLA commitment, eligible customers may qualify for service credits.

Service credits are applied to future invoices and are calculated based on the monthly subscription fees associated with the affected service.

Credit eligibility is determined using verified uptime measurements.

## Uptime Between 99.0% and 99.89%

Customers are eligible for:

**10% Service Credit**

The credit is applied to the next eligible invoice after approval.

---

## Uptime Below 99.0%

Customers are eligible for:

**25% Service Credit**

The credit is applied to the next eligible invoice after approval.

---

# Service Credit Eligibility Requirements

To qualify for service credits:

- The customer must have an active Enterprise agreement.
- The affected service must be covered under the SLA.
- The customer account must be in good standing.
- A valid credit request must be submitted within the required timeframe.
- Downtime must not fall under an excluded category.

Service credits are the sole and exclusive remedy available under this SLA unless otherwise specified in a contractual agreement.

---

# Requesting Service Credits

Eligible Enterprise customers may request service credits if they believe the monthly uptime commitment was not met.

To submit a request, send an email to:

`support@example.com`

Include the following information:

- Tenant ID
- Organization name
- Primary account contact
- Month being claimed
- Description of the service impact
- Relevant incident details, if available

Requests must be submitted within:

**15 calendar days after the end of the affected month**

Requests submitted after this period may not be eligible for review.

---

# Credit Review Process

After receiving a service credit request, our team will:

1. Verify customer eligibility.
2. Review monitoring data.
3. Confirm downtime calculations.
4. Validate SLA coverage.
5. Determine applicable credit amounts.

Customers will be notified of the outcome once the review process has been completed.

Approved credits are generally applied to the next billing cycle.

---

# Frequently Asked Questions

## Does the SLA apply to all subscription plans?

No. The SLA described in this document applies specifically to eligible Enterprise customers unless otherwise stated in a separate agreement.

## How is uptime measured?

Uptime is measured using external third-party monitoring systems that continuously monitor core production services.

## Does scheduled maintenance count as downtime?

No. Scheduled maintenance announced at least 48 hours in advance is excluded from downtime calculations.

## Are service credits issued automatically?

No. Eligible customers must submit a service credit request within the required timeframe.

## How are service credits delivered?

Approved credits are typically applied to the next eligible invoice.

## What happens if an outage is caused by my organization's network?

Customer-side network issues are generally excluded from SLA calculations because they do not reflect platform availability.

---

# Commitment to Reliability

Maintaining a reliable platform is a core priority. Through proactive monitoring, infrastructure redundancy, operational automation, and continuous improvement initiatives, we strive to exceed our uptime commitments and deliver dependable service for mission-critical business operations.

Customers with questions regarding SLA coverage, uptime reporting, or service credits should contact their Customer Success Manager or the support team for additional assistance.
