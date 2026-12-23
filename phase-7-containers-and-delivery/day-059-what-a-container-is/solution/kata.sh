#!/usr/bin/env bash
# Kata: The Inspector. Print the risks of the container $1, one per line. End with 1 if there are any.
look() { docker inspect -f "$1" "$name"; }
name=$1
risks=$(
  case $(look '{{.Config.User}}') in "" | 0 | 0:* | root | root:*) echo "runs as root" ;; esac
  [ "$(look '{{.HostConfig.Memory}}')" = 0 ] && echo "no memory limit"
  [ "$(look '{{.HostConfig.Privileged}}')" = true ] && echo "privileged"
  look '{{range .Mounts}}{{println .Source}}{{end}}' | grep -qx /var/run/docker.sock && echo "holds the Docker socket"
)
[ -z "$risks" ] && exit 0
echo "$risks"
exit 1
