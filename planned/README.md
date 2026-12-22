# Planned stages

**Status: draft. Not deployed and not validated in the lab.**

These files show the intended next step. The syntax is checked in CI. They stay in this folder until each stage has captured results of its own.

| Stage | File | Done when |
|---|---|---|
| HAProxy metrics | `scrape-jobs.yml` | Backend state and request rate appear in Prometheus during a forced failover |
| HTTPS checks from outside the service | `blackbox.yml`, `scrape-jobs.yml` | A stopped backend and an expiring certificate are both detected |
| Alert delivery | `alertmanager.yml` | A test alert is delivered, grouped and resolved, with timestamps |
