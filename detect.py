"""Offline authentication alert demonstration using synthetic CSV data."""
import csv
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

WINDOW = timedelta(minutes=5)
with (Path(__file__).parent / 'logs/authentication.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
for row in rows:
    row['time'] = datetime.fromisoformat(row['timestamp'].replace('Z', '+00:00'))
failures = defaultdict(list)
alerts = {}
for row in sorted(rows, key=lambda r: r['time']):
    key = (row['source_ip'], row['user'], row['host'])
    now = row['time']
    if row['event_id'] == '4625':
        recent = [t for t in failures[key] if now - t <= WINDOW]
        recent.append(now)
        failures[key] = recent
        if len(recent) >= 5:
            alerts[key] = {'count': len(recent), 'last': now, 'success': False}
    elif row['event_id'] == '4624' and key in alerts:
        if now - alerts[key]['last'] <= WINDOW:
            alerts[key]['success'] = True
print(f'Events reviewed: {len(rows)} | Alert groups: {len(alerts)}')
for (ip, user, host), alert in alerts.items():
    print(f'{ip} | {user} | {host} | failures: {alert["count"]} | subsequent success: {alert["success"]}')
