# Zoom QoS Report Lab

**What it does**
- Pulls historical meeting participation and aggregates basic stats to CSV for BI.
- Bonus: Demonstrates QSS (Quality of Service Subscription) webhook receiver to capture QoS metrics like latency/jitter/packet loss (requires QSS add-on + webhook subscription).

**Assumptions**
- Historical reports via Meeting/Reports APIs (JWT/OAuth app).
- QSS path requires the **QSS add-on**, an app with Event Subscriptions, and enabling QSS events.

**Run**
```bash
# Historical CSV
python reports_to_csv.py --from 2025-01-01 --to 2025-01-31 --user me --out jan.csv

# QSS webhook (developer demo)
uvicorn qss_webhook:app --port 8080
```


