# Phase 8: Kubernetes, the cloud and the finish

What to use when one machine isn't enough, what it costs, and proof that you can do it all alone.

**You learn:** Kubernetes, cloud costs, a security review.

**It ends with:** a second shop, built from a one-page letter.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 65 | [The Harbour Master](day-065-the-harbour-master/README.md) | a cluster on your laptop, pods and deployments |
| 66 | [One Address for Many](day-066-one-address-for-many/README.md) | services, settings, secrets, network rules |
| 67 | [Change the Tyre While Driving](day-067-change-the-tyre-while-driving/README.md) | health checks, updates nobody notices, rollbacks |
| 68 | [Rented by the Hour](day-068-rented-by-the-hour/README.md) | what the cloud rents out, who's responsible, no surprise bills |
| 69 | [Look at It Like a Thief](day-069-look-at-it-like-a-thief/README.md) | finding and repairing security holes, and waste |
| 70 | [Final Project: Soko Safi](day-070-final-project-soko-safi/README.md) | everything, from a brief without steps |

## Working on it

```bash
./lab test 65       # check your work
./lab test 65 --solution   # check ours, if you wonder whether your laptop is the problem
```

Days 65 to 67 need `./kube start` first: a small Kubernetes in Docker, with about 1 GB of free memory. `./kube stop` removes it. Day 68 is about paid clouds, and its exercises need no account.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Kubernetes: learn the basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/): in the browser.
- [Kubernetes the hard way](https://github.com/kelseyhightower/kubernetes-the-hard-way): when you want to know what `kind` did for you.
