# Day 46: Take Its Temperature

## The brief

"Is the shop slow today, or is it always like this?" Without numbers from last week, nobody can say. **Monitoring** means writing down the same measurements every few seconds, for ever, so that you can compare. The tool is **Prometheus**: free, runs on your laptop, and used by most of the industry.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 46`, and go in with `./lab shell mon-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Prometheus **visits** each program every few seconds, reads a page of numbers, and stores them with the time. That's called **scraping**. The page is plain text:

```
duka_requests_total{method="GET",status="200"} 1042
```

A **metric** (a name), **labels** in braces (which one exactly), and a value.

- **The shop** has such a page at `/metrics`, on port 8000.
- **node_exporter** is a small program that does the same for the server itself: processor, memory, disks. Port 9100.

```yaml
global:
  scrape_interval: 5s
scrape_configs:
  - job_name: shop
    static_configs:
      - targets: ["web-01:8000"]
```

(This is **YAML**: the spaces at the start of a line show what belongs to what. Never tabs.)

**A counter only goes up**: "1042 requests since the start" tells you little. So you ask how *fast* it grows. The language for asking is **PromQL**:

```promql
up                                                   # 1 if the last visit worked, 0 if not
rate(duka_requests_total[5m])                        # per second, averaged over 5 minutes, one line per label set
sum(rate(duka_requests_total[5m]))                   # added together
sum(rate(duka_requests_total{status=~"5.."}[5m]))    # only status 5xx
```

- `rate` handles restarts, when a counter falls back to 0. Always `rate` first, `sum` second.
- Four numbers tell you most about any service: **traffic** (how many requests), **errors** (how many fail), **latency** (how long they take), and **saturation** (how full the machine is).
- **These pages are for you, not for visitors.** Prometheus listens on `127.0.0.1` here, with a tunnel (Day 28) to look at it. Nobody outside should reach 9090, 9100 or `/metrics`.

## Steps

```bash
./lab start 46
./lab shell mon-01
```

`web-01` runs the shop and node_exporter. `mon-01` has Prometheus, not configured.

1. `prometheus.yml`: visit every 5 seconds; three jobs: `prometheus` (itself, `localhost:9090`), `shop` and `node` (both on `web-01`).
2. `prometheus.service`: runs `/usr/local/bin/prometheus` as the user `prometheus`, with `--config.file=/etc/prometheus/prometheus.yml`, `--storage.tsdb.path=/var/lib/prometheus` (use `StateDirectory`), `--storage.tsdb.retention.time=15d`, and `--web.listen-address=127.0.0.1:9090`. Reload with `HUP`.
3. `install.sh`: make the user, check the settings with `promtool check config`, put things in place, start.
4. `queries.txt`: a PromQL question after each name:
   - `requests_per_second`: all requests to the shop, over 5 minutes
   - `error_percent`: which percentage of requests ended with a 5xx status, over 5 minutes
   - `average_ms`: the average time per request in milliseconds, from `duka_request_seconds_total` and `duka_requests_total`, over 5 minutes
   - `disk_free_percent`: free space on `/`, from `node_filesystem_avail_bytes` and `node_filesystem_size_bytes`, label `mountpoint`
5. `./lab test 46`

To look around: on your laptop, `./lab status` for `mon-01`'s address. In a real job you'd use an SSH tunnel; in the lab, `curl -s 'http://localhost:9090/api/v1/query?query=up' | jq` inside `mon-01` does it.

## The kata: Will It Fill Up?

A disk that's 80% full is fine if it was 80% last year too. In `kata.txt`, write one PromQL question that gives the free bytes on `/` as they'll be **4 hours from now**, if things go on as in the last hour. The function is `predict_linear`.

## When you're stuck

- **`up` is 0**: `curl http://web-01:8000/metrics` from `mon-01`. The shop, the port, or a firewall?
- **`rate` gives nothing**: it needs at least two visits in the window. Wait, or use a longer window.
- **`error_percent` is empty and not 0**: there hasn't been a single 5xx yet, so there's nothing to divide. That's normal.
- **`did not find expected key`**: indentation in the YAML.

## Sources

- [Prometheus: configuration](https://prometheus.io/docs/prometheus/latest/configuration/configuration/) and [query functions](https://prometheus.io/docs/prometheus/latest/querying/functions/)
- [node_exporter](https://github.com/prometheus/node_exporter)
- [Google SRE book: the four golden signals](https://sre.google/sre-book/monitoring-distributed-systems/)
