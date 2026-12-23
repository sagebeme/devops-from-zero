# Day 67: Change the Tyre While Driving

## The brief

On Day 58 you updated the shop one server at a time, and wrote every step yourself: tell the door, wait, change, ask if it's well, tell the door. Kubernetes does all of that. But it can only be as clever as the answers it gets. If nobody tells it how to know that a pod is well, it assumes that "started" is good enough, and replaces your whole shop with a broken one.

## What you'll use

**Where:** on your laptop, with the practice cluster running. `./kube start` makes it, and then each terminal needs `eval "$(./kube env)"` once.

**Probes** are Kubernetes' questions to each pod (Day 39 had the first two):

| Probe | The question | If the answer is no |
|---|---|---|
| `readinessProbe` | Can you take customers? | It gets none, until it says yes |
| `livenessProbe` | Are you still alive? | It's **restarted** |
| `startupProbe` | Have you finished starting? | The other two wait |

**The classic mistake:** a liveness probe that asks about the database. When the database is slow for a minute, Kubernetes restarts all the shops, again and again, and makes a small problem big. So liveness asks `/healthz` (the program only), and readiness asks `/readyz` (with its data).

**A rolling update** replaces the pods a few at a time:

```yaml
  strategy:
    rollingUpdate:
      maxUnavailable: 0      # never fewer than I asked for
      maxSurge: 1            # one more than usual is all right for a while
```

```bash
kubectl set image deployment/shop shop=duka-kube:1.1
kubectl rollout status deployment/shop --timeout=60s     # ends with an error if it doesn't finish
kubectl rollout history deployment/shop
kubectl rollout undo deployment/shop
```

**The last second.** When a pod must go, two things happen at once: it's told to stop, and the Service is told not to send anyone there. If the pod is quicker, a customer meets a closed door. A few seconds of sleep first solves that:

```yaml
          lifecycle:
            preStop:
              sleep:
                seconds: 5
```

## Steps

```bash
./kube start && eval "$(./kube env)"
```

1. `shop.yaml`: Deployment and Service (yesterday's, without settings and secret), plus:
   - `readinessProbe` for `/readyz`, every 2 seconds
   - `livenessProbe` for `/healthz`, every 10 seconds
   - `maxUnavailable: 0`, `maxSurge: 1`
   - the `preStop` sleep
2. `update.sh VERSION`: set the image to `duka-kube:VERSION` and wait up to 45 seconds. If it doesn't finish, go back with `rollout undo`, wait until that's done, and end with 1.
3. Try 1.1. Then try 1.2, which starts and can't reach its data. What do customers see meanwhile? `kubectl get pods` shows it: `0/1 Running`.
4. `./lab test 67`. A customer in the cluster asks all the time, during both updates. They must not see one error.

## The kata: Never Both

Someone switches off a node for maintenance. Kubernetes moves the pods away first. If both shops are on it, it could move both at the same time. In `kata.yaml`, a **PodDisruptionBudget** `shop` says: at least one pod with `app: shop` stays available, whatever happens.

## When you're stuck

- **The pods never get ready**: `kubectl describe pod` shows the probe's answer. Wrong path? Wrong port (8000, not 80)?
- **`RESTARTS` goes up and up**: the liveness probe is too strict, or asks the wrong page.
- **`error: timed out waiting for the condition`**: that's `rollout status` telling you that the new version isn't well. Good.
- **The deployment "hangs" at 1.2**: with `maxUnavailable: 0` it keeps the old pods until the new ones are ready. They never are. That's the protection working.

## Sources

- [Kubernetes: probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) and [container lifecycle hooks](https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/)
- [Kubernetes: rolling updates](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment) and [disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/)
