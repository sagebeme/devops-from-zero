# Day 65: The Harbour Master

## The brief

Compose runs containers on one computer. If that computer dies, so does the shop. With ten computers and fifty containers, somebody has to decide what goes where, notice when one falls over, and start another. **Kubernetes** is that somebody. You tell it what you want, "two shops, always", and it works day and night to keep it true. The name is Greek for the one who steers the ship.

Do you need it? For one shop on two servers: no. Day 58 is simpler and cheaper. But many companies use it, so you should know it. Learn it on your laptop, where it's free.

## What you'll use

**Where:** on your laptop, with the practice cluster running. **Read the warning at the start of the Steps before you make it.** `./kube start` makes it, and then each terminal needs `eval "$(./kube env)"` once.

- **A cluster** is a group of computers, called **nodes**, with Kubernetes on them. Yours has one node, which is a container on your laptop. The tool **kind** makes it.
- **A pod** is the smallest thing Kubernetes runs: one container (sometimes a few) with an address. Pods come and go. Never get attached to one.
- **A Deployment** says "I want this many pods, made like this". If one disappears, it makes another.
- **Two pods of the shop are two copies of one program**, not two services. [Day 61](../../phase-7-containers-and-delivery/day-061-the-whole-shop-in-one-file/README.md#one-program-or-many) explains the difference.
- You write what you want in YAML, a **manifest**, and `kubectl` hands it over:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shop
spec:
  replicas: 2
  selector:
    matchLabels: {app: shop}         # these pods are mine...
  template:                          # ...and this is how I make one
    metadata:
      labels: {app: shop}            # must match the line above
    spec:
      containers:
        - name: shop
          image: duka-kube:1.0
```

```bash
kubectl apply -f shop.yaml          # make it so
kubectl get pods -o wide
kubectl describe pod NAME           # everything about it. The events at the end say what went wrong
kubectl logs NAME
kubectl exec -it NAME -- bash
kubectl port-forward deployment/shop 8000    # a tunnel from your laptop
kubectl explain deployment.spec.replicas     # the manual
```

- **Resources.** `requests` is what a pod is promised, and decides which node it fits on. `limits` is where it's stopped: above the memory limit it's killed (`OOMKilled`). Without them, one greedy pod can starve all the others.
- **Not root**, here too: `securityContext`.

## Steps

**Before you start:** about 2 GB of free memory and 4 GB of disk. The first `./kube start` fetches a lot and takes some minutes. **Careful:** the cluster's node is a container with full rights on your laptop (`--privileged`). It's fine for practice with your own images. Don't run strangers' images in it.

```bash
./kube start
eval "$(./kube env)"                # in every terminal you use
kubectl get nodes
```

The shop's image is in the cluster already, as `duka-kube:1.0`, `1.1` and `1.2`.

1. `shop.yaml`: a Deployment `shop`, two pods, label `app: shop`, image `duka-kube:1.0`, `containerPort: 8000`. Requests: 100m processor (a tenth of one) and 64Mi memory. Limit: 192Mi memory. In the container's `securityContext`: `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, and all `capabilities` dropped.
2. Apply it. Delete a pod with `kubectl delete pod NAME` while `kubectl get pods -w` runs in another terminal. What happens?
3. `kubectl port-forward deployment/shop 8000`, and open <http://localhost:8000>. (On a Mac, [use `curl` instead](../../README.md#how-a-day-works).)
4. `count.sh NUMBER`: change the number of pods with `kubectl scale`, and wait until all are ready (`kubectl rollout status`, at most 60 seconds).
5. `./lab test 65`. (It makes a second cluster for the tests, and removes it at the end. If memory is tight: `./kube stop` first.)

`./kube stop` deletes your cluster when you're done for today.

## The kata: Every Night at Two

A **CronJob** starts a pod by the clock (Day 21, for a cluster). In `kata.yaml`: a CronJob `stocktake`, every night at 2:00 in the time zone `Africa/Nairobi`, image `duka-kube:1.0`, which runs `python -c "print('counted')"`. If the last one still runs, don't start another (`concurrencyPolicy`). Try it now, without waiting: `kubectl create job try --from=cronjob/stocktake`.

## When you're stuck

- **`ImagePullBackOff`**: Kubernetes can't find the image. A spelling mistake? For `kind`, images must be loaded into the cluster. `./kube start` did that for the three.
- **`CrashLoopBackOff`**: it starts, and falls over, again and again. `kubectl logs NAME --previous`.
- **`Pending`**: no node has room for its `requests`. `kubectl describe pod` says which.
- **`selector does not match template labels`**: the two `app: shop` must be the same.
- **`The connection to the server localhost:8080 was refused`**: `eval "$(./kube env)"` in this terminal.

## Sources

- [Kubernetes: Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) and [managing resources](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
- [Kubernetes: CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/)
- [kind: quick start](https://kind.sigs.k8s.io/docs/user/quick-start/)
