# Day 47: Ring the Bell

## The brief

Numbers nobody looks at are just a full disk. You need two things: a **dashboard**, for people who are looking, and an **alert**, for when nobody is. Both are easy to do badly. An alarm that rings every night for nothing is switched off within a week, and then the real one rings and nobody hears.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 47`, and go in with `./lab shell mon-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

**Alert rules** live in Prometheus:

```yaml
groups:
  - name: shop
    rules:
      - alert: ShopDown
        expr: up{job="shop"} == 0
        for: 1m
        labels:
          severity: page
        annotations:
          summary: "The shop on {{ $labels.instance }} doesn't answer"
```

- `expr` is a PromQL question. If it gives an answer, something's wrong.
- **`for` is the difference between an alarm and a nuisance**: it must stay wrong this long before it rings.
- **Ring for what customers feel** ("one request in twenty fails"), not for every cause ("the processor is busy"). Ask of each alert: what would I *do* at 3 a.m.? If the answer is "nothing until morning", it's a `ticket`, not a `page`.

**Alertmanager** gets the alerts from Prometheus. It groups them, so that ten broken servers make one message, and sends them on: email, chat, phone, or any web address (a **webhook**).

```yaml
route:
  receiver: tickets                  # where everything goes...
  group_by: [alertname]
  group_wait: 5s
  repeat_interval: 4h
  routes:
    - matchers: [severity="page"]    # ...except this
      receiver: phone
receivers:
  - name: tickets
    webhook_configs:
      - url: http://127.0.0.1:9099/tickets
```

**Grafana** draws. You can click a dashboard together in the browser, but then it lives only there. Give it files, and it lives in Git. That's called **provisioning**.

```bash
promtool check rules alerts.yml
promtool test rules alerts_test.yml            # try the rules on made-up numbers!
amtool check-config alertmanager.yml
```

## Steps

```bash
./lab start 47
./lab shell mon-01
```

Prometheus, Alertmanager and Grafana are installed as services and read `/etc/prometheus/`, `/etc/alertmanager/` and `/etc/grafana/provisioning/`. A small stand-in for the phone company listens on port 9099 and writes what it gets to `/tmp/phone` and `/tmp/tickets`.

1. `alerts.yml`, three rules:
   - `ShopDown`: the job `shop` can't be reached for 1 minute. `severity: page`
   - `ShopErrors`: more than 5% of requests (over 5 minutes) end in 5xx, for 5 minutes. `severity: page`
   - `DiskFilling`: less than 15% free on `/` for 10 minutes. `severity: ticket`

   Each has a `summary`.
2. `alertmanager.yml`: pages go to `http://127.0.0.1:9099/phone`, everything else to `/tickets`, grouped by `alertname`.
3. `datasource.yml`: tells Grafana about Prometheus at `http://127.0.0.1:9090`, with the `uid` `prometheus`.
4. `dashboard.json`: it's there, with the questions missing. Fill in the `expr` of the panels "Requests per second", "Errors, percent", "Average time, ms" and "Disk free, percent". (Yesterday's work!)
5. `install.sh` is given. Run it, then `./lab test 47`.

To see Grafana, find `mon-01`'s address with `./lab status` and open `http://ADDRESS:3000`. (That needs a browser on Linux: on Windows or a Mac [it can't reach the server](../../README.md#how-a-day-works). The tests don't need it.) The user and password in this lab are `admin` and `admin`. On a real server, change them first.

## The kata: Sort the Alarms

In `kata.txt`, write `page`, `ticket` or `nothing` after each:

```
nobody can pay, since 3 minutes=
the certificate runs out in 12 days=
one of two web servers restarted once and is fine=
the processor was at 95% for 20 seconds=
last night's backup failed=
```

## When you're stuck

- **The alert is `pending`, not `firing`**: it's waiting for `for` to pass.
- **It fires and no message comes**: `http://localhost:9093` (Alertmanager) shows what it received. `amtool config routes test --config.file=alertmanager.yml severity=page` shows where it would go.
- **`ShopErrors` never fires**: compare a percentage with 5, or a share with 0.05. Not one with the other.
- **Grafana shows "No data"**: does the `uid` in the panel match the data source's?

## Sources

- [Prometheus: alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/) and [unit testing for rules](https://prometheus.io/docs/prometheus/latest/configuration/unit_testing_rules/)
- [Alertmanager: configuration](https://prometheus.io/docs/alerting/latest/configuration/)
- [Grafana: provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/)
- [Google SRE workbook: alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
