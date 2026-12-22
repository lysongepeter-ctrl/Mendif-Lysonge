# SOC Analyst Lab | Authentication Alert Triage

**Portfolio:** [Mendif-Lysonge](https://github.com/lysongepeter-ctrl/Mendif-Lysonge)  
**Level:** SOC Tier 1 / introductory Tier 2 | **Environment:** Simulated

**Career interests:** Open to SOC Analyst Tier 1, junior Tier 2, Security Monitoring and Cyber Defence opportunities across the UK and EU.

## Tools and technologies
| Tool | Portfolio practice |
|---|---|
| Microsoft Sentinel | SIEM investigation and KQL detection examples |
| Splunk | SPL alert detection examples |
| Python | Offline log analysis and event correlation |
| Windows Security Events | Authentication event IDs 4624 and 4625 |
| MITRE ATT&CK | Suspected technique mapping |


## Objective
Investigate repeated Windows authentication failures followed by a successful login, assess possible account compromise, and document the appropriate escalation.

## Workflow
1. Review the synthetic events in [logs/authentication.csv](logs/authentication.csv).
2. Run the Python detection script to identify five or more failed logons within a rolling five-minute window grouped by source IP, user and host.
3. Correlate any success for the same source, user and host within five minutes of the latest failure.
4. Review the [incident report](reports/incident-001.md).
5. Review the [illustrative Splunk SPL](detections/splunk.md) and [Microsoft Sentinel KQL investigation guide](detections/sentinel.md).
6. Compare your findings with the [sample detection output](reports/detection-output.txt).

## Requirements and execution
Python 3 (standard library only); no external packages or live systems.

```bash
python detect.py
```

## Expected findings
| Metric | Result |
|---|---|
| Events reviewed | 9 |
| Suspicious failed logons | 6 |
| Subsequent suspicious successful logons | 1 |
| Alert groups | 1 |
| Proposed priority | High, pending validation |
| Disposition | Escalate for Tier 2 review |

## Skills exercised
- **Tier 1:** alert validation, event review, severity assessment, documentation and escalation.
- **Introductory Tier 2:** correlation, investigation scoping, recommendations for containment and detection tuning.

## MITRE ATT&CK mapping
[T1110.001 – Password Guessing](https://attack.mitre.org/techniques/T1110/001/) is a *suspected* technique. Repeated failures are not conclusive evidence of an attack.

## Responsible-use notes
All evidence and incident details are **fictional training data**. IP addresses are documentation-only addresses. The Python script is an offline demonstration, not a live SIEM. The Splunk SPL and Microsoft Sentinel KQL are illustrative and have not been executed in live SIEM workspaces. No live attacks, threat-intelligence checks or containment activities were performed.
