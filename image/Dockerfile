# The practice servers. One file, four kinds of server:
#   server   Ubuntu with the tools the lessons use, started by systemd like a real server
#   data     the same, plus MySQL           (Phase 5)
#   control  the same, plus Ansible, Puppet and OpenTofu   (Phase 6)
#   monitor  the same, plus Prometheus, Alertmanager and Grafana   (Phase 5)
# "./lab" builds them for you.
FROM ubuntu:26.04 AS server
ENV DEBIAN_FRONTEND=noninteractive LANG=C.UTF-8
# Docker's Ubuntu leaves out the manual pages; Day 3 needs them, so allow them before installing.
RUN rm -f /etc/dpkg/dpkg.cfg.d/excludes \
 && apt-get update -qq \
 && apt-get install -y -qq --no-install-recommends \
      systemd systemd-sysv dbus sudo adduser openssh-server openssh-client \
      nginx haproxy gunicorn python3-flask python3-pymysql python3-requests python3-pytest python3-yaml certbot \
      ufw iproute2 iputils-ping bind9-dnsutils bind9-utils traceroute tcpdump netcat-openbsd curl ca-certificates \
      cron logrotate rsync git nano less tree file man-db manpages jq procps psmisc lsof strace \
      shellcheck apache2-utils prometheus-node-exporter bsdextrautils \
 && if [ "$(dpkg-divert --truename /usr/bin/man)" != /usr/bin/man ]; then \
      rm -f /usr/bin/man && dpkg-divert --quiet --remove --rename /usr/bin/man; fi \
 && apt-get install -y -qq --reinstall bash grep sed findutils tar gzip procps passwd login util-linux coreutils-from-uutils gnu-coreutils rust-coreutils >/dev/null \
 && rm -rf /var/lib/apt/lists/*
# Nothing runs until a lesson starts it, except SSH.
RUN systemctl disable nginx haproxy cron prometheus-node-exporter certbot.timer >/dev/null 2>&1; \
    systemctl mask tmp.mount systemd-modules-load.service >/dev/null 2>&1; \
    rm -f /etc/nginx/sites-enabled/default /etc/ssh/ssh_host_*; \
    systemctl disable ssh.socket >/dev/null 2>&1; systemctl enable ssh >/dev/null 2>&1; true
COPY ssh-host-keys.service /etc/systemd/system/
COPY haproxy-in-a-container.conf /etc/systemd/system/haproxy.service.d/
RUN systemctl enable ssh-host-keys >/dev/null 2>&1
# Amina looks after the servers. She can use sudo without a password, because this is only a practice server.
RUN deluser --quiet ubuntu 2>/dev/null; \
    useradd --create-home --shell /bin/bash --uid 1000 amina \
 && echo 'amina ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/amina && chmod 440 /etc/sudoers.d/amina
# Let's Encrypt's own practice server, for Day 37.
COPY --from=ghcr.io/letsencrypt/pebble:2.10.3 /app /usr/local/bin/pebble
STOPSIGNAL SIGRTMIN+3
CMD ["/sbin/init"]

FROM server AS data
RUN apt-get update -qq \
 && apt-get install -y -qq --no-install-recommends mysql-server mysql-client \
 && systemctl disable mysql >/dev/null 2>&1; rm -rf /var/lib/apt/lists/*
COPY mysql-for-a-laptop.cnf /etc/mysql/mysql.conf.d/00-laptop.cnf
# MySQL ignores settings files that everyone may write to, which is how files look when they come from a Windows disk.
RUN chmod 644 /etc/mysql/mysql.conf.d/00-laptop.cnf \
 && rm -f /var/lib/mysql/auto.cnf  # MySQL's own identity: without this, every practice server would claim the same one

FROM server AS monitor
COPY --from=prom/prometheus:v3.17.0 /bin/prometheus /bin/promtool /usr/local/bin/
COPY --from=prom/alertmanager:v0.35.1 /bin/alertmanager /bin/amtool /usr/local/bin/
# Only the parts of Grafana the course uses: its other data sources would add half a gigabyte.
COPY --from=grafana/grafana:13.4.1 /usr/share/grafana/bin /usr/share/grafana/bin
COPY --from=grafana/grafana:13.4.1 /usr/share/grafana/conf /usr/share/grafana/conf
COPY --from=grafana/grafana:13.4.1 /usr/share/grafana/public /usr/share/grafana/public
COPY --from=grafana/grafana:13.4.1 /usr/share/grafana/data/plugins-bundled/prometheus /usr/share/grafana/data/plugins-bundled/prometheus

FROM server AS control
COPY --from=ghcr.io/opentofu/opentofu:1.13-minimal /usr/local/bin/tofu /usr/local/bin/tofu
RUN apt-get update -qq \
 && apt-get install -y -qq --no-install-recommends ansible-core ansible-lint puppet-agent puppet-lint \
 && rm -rf /var/lib/apt/lists/*
COPY play /usr/local/bin/play
RUN chmod 755 /usr/local/bin/play
