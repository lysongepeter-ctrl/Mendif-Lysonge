# SOC Analyst Case Study — Suspected Account Compromise

**SOC-001 · Synthetic Windows authentication logs · Tier 1 triage and Tier 2 escalation planning**

I investigated six failed logons followed 30 seconds later by a successful logon to the same account on the same workstation from the same IP address. I recommended **high-priority Tier 2 review** because the successful logon could indicate unauthorised access. The sequence met the detection criteria, but the available logs could not establish who signed in.

[Incident report](reports/incident-001.md) · [Authentication logs](logs/authentication.csv) · [Detection output](reports/detection-output.txt)

## Investigation timeline

On 15 January 2026, seven of nine synthetic events involved `jsmith` on `WS02` from `198.51.100.23`.

| Time (UTC) | Windows event | Finding |
|---|---|---|
| 09:01–09:02:30 | 4625 | Four failed logons at 30-second intervals |
| 09:03 | 4625 | Fifth failure reached the alert threshold |
| 09:03:30 | 4625 | Sixth failure from the same source |
| 09:04 | 4624 | Successful logon 30 seconds after the last failure |

The other two events involved `alice` on `WS01`. A successful logon preceded a single failure, so this group did not trigger an alert.

## Triage and escalation

```mermaid
flowchart TD
    A[Group events by IP, account and host] --> B{Five failures within five minutes?}
    B -->|No| C[Below threshold]
    B -->|Yes| D{Success within five minutes of last failure?}
    D -->|No| E[Review failed logons separately]
    D -->|Yes| F[Assess possible unauthorised access]
    F --> G[Recommend Tier 2 review for SOC-001]
```

**Assessment:** The sequence is consistent with [MITRE ATT&CK T1110.001 — Password Guessing](https://attack.mitre.org/techniques/T1110/001/). A legitimate user retrying a password or a service using stale credentials could also explain the failures. The CSV lacks logon type, MFA results and post-login activity, so the priority remains provisional.

### Recommended Tier 2 handoff

1. Verify the sign-in with the account owner and check whether the source IP matches expected VPN or device activity.
2. Review logon type, MFA results and endpoint activity after 09:04. Check for other accounts affected by the same source.
3. Preserve relevant logs. If evidence confirms unauthorised access, coordinate session revocation and a password reset with the incident lead.

## Detection methods

| Implementation | What it detects |
|---|---|
| [Python](detect.py) | Five or more failures in a rolling five-minute window, with a flag for a subsequent success within five minutes of the latest qualifying failure |
| [Microsoft Sentinel KQL](detections/sentinel.md) | Five or more failures in a fixed five-minute bucket followed by a matching success |
| [Splunk SPL](detections/splunk.md) | Five or more failures in a fixed five-minute bucket. Successful logons require separate review. |

## Reproduce the offline investigation

From the repository root, run the script with Python 3. It uses only the standard library.

```bash
python detect.py
```

Expected output from the supplied CSV

```text
Events reviewed: 9 | Alert groups: 1
198.51.100.23 | jsmith | WS02 | failures: 6 | subsequent success: True
```

## Scope and responsible use

All evidence and incident details are fictional. The IP addresses are reserved for documentation. The escalation is simulated. The Sentinel and Splunk queries are illustrative and have not been run in live SIEM workspaces. No live attacks, threat-intelligence checks or containment actions were performed.

## Career interests

Open to SOC Analyst Tier 1, junior Tier 2, Security Monitoring and Cyber Defence opportunities across the UK and EU.
