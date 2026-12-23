#!/usr/bin/env bash
# The whole shop, with one fault. (Reading this file spoils the project.)
case $(hostname) in
  db-01)
    printf '# So that the web servers can reach the database.\n[mysqld]\nbind-address = 0.0.0.0\n' > /etc/mysql/mysql.conf.d/zz-duka.cnf
    printf "# Tuesday 10:12. The database was open to the whole network! Closed it.\n[mysqld]\nbind-address = 127.0.0.1\n" \
      > /etc/mysql/mysql.conf.d/zz-tidy-up.cnf
    chmod 644 /etc/mysql/mysql.conf.d/zz-*.cnf
    systemctl enable --quiet --now mysql 2> /dev/null
    mysql -e "CREATE DATABASE duka"
    mysql duka < /shop/schema.sql
    for web in web-01 web-02; do
      address=$(getent hosts $web | awk '{print $1}')
      mysql -e "CREATE USER 'duka'@'$address' IDENTIFIED BY 'lab-only-4417';
        GRANT SELECT ON duka.products TO 'duka'@'$address'; GRANT SELECT, INSERT ON duka.orders TO 'duka'@'$address'"
    done
    ;;
  web-*)
    useradd --system --no-create-home --shell /usr/sbin/nologin duka
    install -D -m 644 /shop/duka.py /srv/duka/app/duka.py
    install -D -m 600 /dev/null /etc/duka/duka.env
    printf 'DUKA_DB_HOST=db-01\nDUKA_DB_USER=duka\nDUKA_DB_PASSWORD=lab-only-4417\nDUKA_DB_NAME=duka\n' > /etc/duka/duka.env
    cat > /etc/systemd/system/duka.service <<'E'
[Unit]
Description=Duka Letu's shop
[Service]
User=duka
EnvironmentFile=/etc/duka/duka.env
ExecStart=/usr/bin/gunicorn --chdir /srv/duka/app --bind 0.0.0.0:8000 --threads 4 --no-control-socket --capture-output duka:app
Restart=on-failure
[Install]
WantedBy=multi-user.target
E
    systemctl daemon-reload
    systemctl enable --quiet --now duka 2> /dev/null
    ;;
  lb-01)
    cat > /etc/haproxy/haproxy.cfg <<'E'
global
    user haproxy
    group haproxy
defaults
    mode http
    timeout connect 3s
    timeout client 30s
    timeout server 30s
frontend door
    bind :80
    default_backend shops
backend shops
    option httpchk GET /readyz
    default-server check inter 1s fall 2 rise 2 init-addr last,libc,none
    server web-01 web-01:8000
    server web-02 web-02:8000
E
    systemctl enable --quiet haproxy 2> /dev/null
    systemctl restart haproxy
    ;;
esac
