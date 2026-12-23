# Day 66: One Address for Many

## The brief

Pods come and go, and each new one has a new address. So who does the customer call? And where do the settings and the token go? They can't be baked into the box: the same box must run in practice and in production.

## What you'll use

**Where:** on your laptop, with the practice cluster running. `./kube start` makes it, and then each terminal needs `eval "$(./kube env)"` once.

**A Service** is one name and one address that never change, in front of all the pods with a certain label. It's Day 38's load balancer, built in:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: shop
spec:
  selector: {app: shop}      # send visitors to pods with this label
  ports:
    - port: 80               # here...
      targetPort: 8000       # ...to there
```

Inside the cluster, everybody can now ask `http://shop/`.

**A ConfigMap** holds settings, and **a Secret** holds secrets. A container takes all their entries as environment variables with `envFrom`:

```yaml
          envFrom:
            - configMapRef: {name: shop}
            - secretRef: {name: shop}
```

- **A Secret isn't secret by itself.** It's written in base64, which is another alphabet and no lock. `echo a2FyaWJ1 | base64 -d` opens it. Anyone who may read Secrets in the cluster can read it. So: no Secret manifest in Git, and give few people that right.
- **A pod reads its environment once, at the start.** After changing a ConfigMap: `kubectl rollout restart deployment/shop`.
- **From outside**: `kubectl port-forward service/shop 8080:80` is for you. For customers there's a **Gateway** (the successor of "Ingress"; the best-known program for Ingress, ingress-nginx, was retired in March 2026), or a cloud's load balancer, which costs money.

**A NetworkPolicy** is the firewall. Without one, every pod in the cluster can reach every other.

## Steps

```bash
./kube start && eval "$(./kube env)"
```

1. `config.yaml`: a ConfigMap `shop` with `SHOP_NAME: Duka Letu Mombasa`.
2. `secret.sh`: make the Secret `shop` with `DUKA_TOKEN`, a new random value from `openssl rand -hex 16`, unless it's there already. No file with the token, and nothing printed.
3. `shop.yaml`: yesterday's Deployment, with `envFrom` for both, and a Service `shop`, port 80. (`---` on its own line separates two things in one file.)
4. `policy.yaml`: a NetworkPolicy `shop` for the pods `app: shop`: only pods with the label `role: door` may reach them, and only on port 8000. (The pod's port, not the Service's.)
5. `deploy.sh`: everything in the right order, then wait until the shop is ready.
6. `./lab test 66`

## The kata: What Must Stay

A pod's files die with it. A **PersistentVolumeClaim** asks the cluster for storage that stays. In `kata.yaml`: a claim `notebook` (`ReadWriteOnce`, 100Mi), and a pod `writer` (image `duka-kube:1.0`) that mounts it at `/notes`, and runs `sh -c 'date >> /notes/book; cat /notes/book; sleep 3600'`. Delete the pod and apply again: `kubectl logs writer` shows two dates. The shop's user may write there only if the volume belongs to its group: `fsGroup: 10001` in the *pod's* `securityContext`.

## When you're stuck

- **The Service answers nobody**: `kubectl get endpointslices`. Empty? Then the selector doesn't match the pods' labels.
- **`CreateContainerConfigError`**: the ConfigMap or the Secret isn't there. Order!
- **The policy lets everybody in**: does its `podSelector` match? And a policy needs a network plug-in that obeys it. kind's does.
- **`secrets "shop" already exists`**: look first, with `kubectl get secret shop`.

## Sources

- [Kubernetes: Services](https://kubernetes.io/docs/concepts/services-networking/service/), [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/) and [Secrets: good practices](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)
- [Kubernetes: network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/) and [persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)
- [Kubernetes: Ingress NGINX retirement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) and [Gateway API](https://gateway-api.sigs.k8s.io/)
