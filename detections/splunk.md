# Example Splunk SPL — failed authentication

Illustrative query for Windows events with normalized fields; adapt index and field names to the environment. Not tested in Splunk.

```spl
index=windows EventCode=4625
| bin _time span=5m
| stats count AS failures BY _time src user host
| where failures >= 5
```

Fixed windows can miss events across bucket boundaries. The Python demonstration uses a rolling window. Investigate EventCode 4624 for the same source, account and host after the alert. Tune thresholds for expected authentication behaviour.
