![Observability and Linux Performance](assets/banner.png)

# Observability and Linux Performance

![Status](https://img.shields.io/badge/status-in_progress-d29922)
[![Checks](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-08-enterprise-observability/actions/workflows/checks.yml/badge.svg)](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-08-enterprise-observability/actions/workflows/checks.yml)

Prometheus and Grafana monitoring for the three-node Linux platform, with alert rules that are tested like code.

> [!NOTE]
> **How to read this repository.** The results are the ones recorded in the original lab. The code is a clean reference version of the design, prepared for publication with example names and addresses. It is not an export of the original environment. Lab evidence is listed in [`evidence/`](evidence/) and is added only after it has been sanitised.

## Status

| Stage | State |
|---|---|
| Node Exporter on three nodes | Working in the lab |
| Prometheus scraping SECOPS, APP-01 and APP-02 | Working in the lab |
| Grafana dashboard with six panels | Working in the lab |
| HAProxy metrics | Planned |
| HTTPS checks with Blackbox Exporter | Planned |
| Alert delivery with Alertmanager | Planned |

Drafts for the planned stages are in [`planned/`](planned/). They are kept apart because they have not been validated in the lab.

## Architecture

![Monitoring architecture](assets/architecture.png)

## Dashboard

| Panel | Question it answers |
|---|---|
| Node status | Is every node answering? |
| CPU utilisation | Is compute the bottleneck? |
| Memory utilisation | Is memory short, leaving out reclaimable cache? |
| Filesystem utilisation | Which disk needs attention? |
| Network throughput | Is traffic unusual or uneven? |
| Load per core | Is work waiting in a queue? |

Import [`grafana/linux-fleet.json`](grafana/linux-fleet.json) and choose your Prometheus data source. This is a reference version with six panels. The original may use different queries.

## Alerts

| Alert | Fires when | Why it is written this way |
|---|---|---|
| `NodeDown` | No answer for 1 minute | One missed scrape is not an outage |
| `NodeCpuHigh` | Above 85% for 10 minutes | Short peaks are normal |
| `NodeMemoryHigh` | Above 90% for 5 minutes | Uses `MemAvailable`, not `MemFree` |
| `NodeDiskWillFill` | Above 70% **and** on course to fill within 24 hours | A full but stable disk should not wake anyone |

Each alert links to a section of the [runbook](docs/runbook.md). Until Alertmanager is deployed, alerts are visible in Prometheus but are not sent to anyone.

## Check it

```bash
promtool check config prometheus/prometheus.yml
promtool test rules prometheus/tests/alerts.test.yml
tests/check_dashboard.py http://localhost:9090      # every panel query must return data
```

The rule tests replay made-up time series. They confirm that an alert fires when it should **and** stays silent when it should not.

## Deploy

```bash
pip install ansible
# Edit ansible/inventory/hosts.yml and prometheus/prometheus.yml.
cd ansible && ansible-playbook node-exporter.yml --ask-become-pass
```

Node Exporter has no login, so the playbook binds it to the management address and allows only the Prometheus server through the firewall.

## Repository map

| Path | Purpose |
|---|---|
| [`prometheus/`](prometheus/) | Configuration, recording rules, alerts and rule tests |
| [`grafana/`](grafana/) | Dashboard |
| [`ansible/`](ansible/) | Node Exporter deployment |
| [`docs/runbook.md`](docs/runbook.md) | What to do for each alert |
| [`planned/`](planned/) | Drafts, not validated |

## Related labs

- [Lab 07: High-Availability Linux](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-07-high-availability-linux) is the platform being monitored.
- [Lab 06: Linux Fleet Management](https://github.com/Haris-Ali-CybersecurityAnalyst/lab-06-linux-fleet-management) is the server baseline.

---

**Haris Ali** · [GitHub](https://github.com/Haris-Ali-CybersecurityAnalyst) · [LinkedIn](https://www.linkedin.com/in/harisali-infosec) · [All labs](https://github.com/Haris-Ali-CybersecurityAnalyst/cybersecurity-labs-portfolio)
