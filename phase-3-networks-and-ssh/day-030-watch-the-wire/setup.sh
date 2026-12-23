#!/usr/bin/env bash
# A login page over plain HTTP, someone who logs in every second, and a log of guessed passwords.
# The password is made up for this lab.
mkdir -p /srv/duka && cat > /srv/duka/admin.py <<'E'
import http.server


class Admin(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.headers.get("Authorization") else 401)
        self.end_headers()
        self.wfile.write(b"Welcome\n")

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(("", 80), Admin).serve_forever()
E
systemd-run -q --unit admin python3 /srv/duka/admin.py
for _ in $(seq 225); do nc -z localhost 80 && break; sleep 0.2; done
systemd-run -q --unit visitor bash -c 'while true; do curl -s -u wanjiru:maziwa-lala http://localhost/ > /dev/null; sleep 1; done'
{
  for i in $(seq 9); do echo "Mar 14 02:00:0$i web-01 sshd-session[70$i]: Failed password for root from 203.0.113.50 port 5100$i ssh2"; done
  for u in oracle test oracle admin oracle test; do echo "Mar 14 02:10:00 web-01 sshd-session[711]: Failed password for invalid user $u from 198.51.100.9 port 51240 ssh2"; done
  echo "Mar 14 07:30:00 web-01 sshd-session[720]: Failed password for amina from 192.0.2.10 port 40000 ssh2"
  echo "Mar 14 07:30:09 web-01 sshd-session[720]: Accepted publickey for amina from 192.0.2.10 port 40000 ssh2"
} > /var/log/duka-auth.log
