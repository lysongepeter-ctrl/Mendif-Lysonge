# Incident SOC-001 — Suspected password guessing

**Status:** Simulated escalation | **Priority:** High (provisional)

## Evidence and timeline (UTC)
| Time | Observation |
|---|---|
| 09:01–09:03:30 | Six failed logons (4625) for jsmith on WS02 from 198.51.100.23 |
| 09:03 | Five-failure detection threshold reached |
| 09:04 | Successful logon (4624) from the same source, user and host |

## Tier 1 assessment
True positive for the detection condition; malicious activity and compromise remain unconfirmed. Escalate because a successful login followed repeated failures. The other two events do not meet the threshold.

## Tier 2 investigation plan
Validate source ownership and user activity; examine logon type, MFA, VPN and endpoint telemetry; search for other affected accounts and post-login activity. Preserve relevant logs. Consider benign explanations such as forgotten passwords or automated services.

## Observables
Source: 198.51.100.23 (reserved example address); account: jsmith; host: WS02. These are simulated observables, not verified malicious IOCs.

## Recommended response
If unauthorized access is substantiated, coordinate session revocation, password reset and appropriate account restrictions with the incident lead. Review MFA and authentication policy. No containment was actually performed.

## Closure criteria
Document user verification, scope, evidence, authorized actions and final disposition. This exercise remains an example escalation, not a closed real incident.
