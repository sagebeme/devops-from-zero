#!/usr/bin/env bash
# Ask https://duka.test/ 20 times through this load balancer. Print how often each server answered, and the failures.
declare -A count=([web-01]=0 [web-02]=0 [failed]=0)
for (( i = 0; i < 20; i++ )); do
  name=$(curl -s --fail --max-time 5 -o /dev/null -w '%header{x-served-by}' --cacert /etc/haproxy/certs/duka.crt \
    --resolve duka.test:443:127.0.0.1 https://duka.test/) || name=failed
  count[$name]=$((count[$name] + 1))
done
for name in web-01 web-02 failed; do
  echo "$name: ${count[$name]}"
done
(( count[failed] == 0 ))
