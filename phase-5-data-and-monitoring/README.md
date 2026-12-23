# Phase 5: Data, monitoring and fixing things

Where the orders live, how you know the shop is well, and what to do when it isn't.

**You learn:** MySQL, backups, replication, Prometheus, Grafana, alerts, finding faults.

**It ends with:** a real-looking outage, repaired and written up.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 43 | [One List of Orders](day-043-one-list-of-orders/README.md) | MySQL with the least access needed |
| 44 | [Prove It](day-044-prove-it/README.md) | `mysqldump`, restoring, point-in-time recovery |
| 45 | [The Understudy](day-045-the-understudy/README.md) | a second copy that follows the first: replication |
| 46 | [Take Its Temperature](day-046-take-its-temperature/README.md) | metrics with Prometheus, PromQL |
| 47 | [Ring the Bell](day-047-ring-the-bell/README.md) | alert rules, Alertmanager, a Grafana dashboard |
| 48 | [Four Broken Shops](day-048-four-broken-shops/README.md) | a method for repairs, and four servers to repair |
| 49 | [No Clues](day-049-no-clues/README.md) | `strace`, file limits, crowds, a full disk |
| 50 | [Project: The Outage](day-050-project-the-outage/README.md) | an outage from alarm to postmortem |

## Working on it

```bash
./lab start 43      # the day's practice servers
./lab shell        # go in (exit brings you back)
./lab test 43       # check your work
./lab stop         # clear up
```

This phase needs two larger images (MySQL, and Prometheus with Grafana). They're built the first time you need them, and take about 1.5 GB more.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Google's SRE book: monitoring](https://sre.google/sre-book/monitoring-distributed-systems/): where the four signals of Day 46 come from.
- [Use The Index, Luke](https://use-the-index-luke.com/): why a query is slow.
