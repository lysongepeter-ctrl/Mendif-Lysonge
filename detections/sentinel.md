# Microsoft Sentinel – Authentication investigation

## Goal
Practise SIEM alert triage using Kusto Query Language (KQL).

- Review [sentinel.kql](sentinel.kql) for a fixed five-minute failure threshold followed by a successful logon.
- In an authorised Sentinel workspace with Windows SecurityEvent data, open Logs and adapt the query to the available fields and time range.
- Examine account, source IP, device, and timing. Check logon type, MFA and endpoint evidence before assigning severity.
- Escalate suspected compromise and document the findings using the [sample incident report](../reports/incident-001.md).

The CSV is synthetic and is not automatically ingested into Sentinel. The KQL is an illustrative query, not a deployed analytics rule, and has not been executed in a live workspace. Fixed time buckets can miss events that cross bucket boundaries. It returns correlated successes only; review failure-only alerts separately.

## Learning resources
- [Microsoft Learn: SecurityEvent schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/securityevent)
- [Microsoft Sentinel documentation](https://learn.microsoft.com/en-us/azure/sentinel/)
- [Microsoft security operations analyst training](https://learn.microsoft.com/en-us/credentials/certifications/security-operations-analyst/)
