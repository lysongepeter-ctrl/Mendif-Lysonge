# Microsoft Sentinel — Authentication investigation

**Scope:** The [KQL query](sentinel.kql) is illustrative. It has not been run in a live workspace or deployed as an analytics rule. Sentinel does not automatically ingest the [synthetic CSV](../logs/authentication.csv).

## How the detections differ

Both approaches group Windows events by source IP, account and host.

| Feature | [Offline Python](../detect.py) | Sentinel KQL |
|---|---|---|
| Failure threshold | At least five 4625 events | At least five 4625 events |
| Time window | Rolling five minutes | Fixed five-minute buckets |
| Success check | Flags a matching 4624 within five minutes of the latest qualifying failure | Returns matching 4624 events after the bucket’s last failure and within five minutes of it |
| Failures without a success | Reports the group with `False` | Excludes the group |
| Evidence | [Sample output](../reports/detection-output.txt) | Awaiting workspace validation |

## Detection limitations

Three failures at 09:04 and two at 09:05 would meet the rolling threshold. The KQL query would split them across two buckets, leaving both below threshold. A separate review of failed logons is also needed because the query requires a subsequent success.

## Investigate in an authorised workspace

1. Open Logs and confirm that `SecurityEvent` contains Windows logon events. Check the mappings for `IpAddress`, `TargetAccount` and `Computer`.
2. Adjust the query’s one-hour lookback to cover the investigation period. Compare any matches with the underlying 4625 and 4624 timestamps.
3. Verify source ownership and user activity. Review logon type, MFA, VPN and endpoint evidence where available.
4. Document benign explanations, missing evidence and the escalation decision using the [sample incident report](../reports/incident-001.md).

## Learning resources
- [Microsoft Learn: SecurityEvent schema](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/securityevent)
- [Microsoft Sentinel documentation](https://learn.microsoft.com/en-us/azure/sentinel/)
- [Microsoft security operations analyst training](https://learn.microsoft.com/en-us/credentials/certifications/security-operations-analyst/)
