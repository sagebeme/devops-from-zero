#!/usr/bin/env bash
# Look for problems on this server, as root, and change nothing. One line for each. Ends with 1 if there are any.
staff=$(dirname "$0")/staff.txt
problems=$(
  settings=$(sshd -T)
  grep -qx 'passwordauthentication no' <<< "$settings" || echo "ssh-password"
  grep -qx 'permitrootlogin no' <<< "$settings" || echo "ssh-root"
  ufw status | grep -q '^Status: active' || echo "firewall-off"
  ss -Hltn | awk '{print $4}' | grep -E '^(0\.0\.0\.0|\*|\[::\]):' | grep -oE '[0-9]+$' | sort -nu |
    grep -vxE '22|80|443' | sed 's/^/port /'
  awk -F: '$7 ~ /^\/bin\/(ba)?sh$/ && $1 != "root" {print $1}' /etc/passwd | sort | grep -vxFf "$staff" | sed 's/^/login /'
  grep -hE '^[^#].*NOPASSWD: *ALL' /etc/sudoers.d/* | awk '{print $1}' | sort -u | grep -vxFf "$staff" | sed 's/^/sudo /'
  find /etc/duka /srv -type f -perm -o=r -exec grep -lE '(PASSWORD|TOKEN|SECRET)=' {} + | sort | sed 's/^/secret /'
)
[ -z "$problems" ] && exit 0
echo "$problems"
exit 1
