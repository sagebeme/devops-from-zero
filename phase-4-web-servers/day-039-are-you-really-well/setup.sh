#!/usr/bin/env bash
# Web servers that can be made sick with a file, and a practice certificate on the load balancer.
if [ "$(hostname)" = lb-01 ]; then
  mkdir -p /etc/haproxy/certs && cd /etc/haproxy/certs || exit
  openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 60 -keyout duka.key -out duka.crt \
    -subj /CN=duka.test -addext subjectAltName=DNS:duka.test 2> /dev/null
  chmod 600 duka.key
  exit
fi
mkdir -p /srv/duka && cat > /srv/duka/app.py <<'E'
import http.server
import os
import socket


class App(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        sick = os.path.exists("/srv/duka/sick")
        self.send_response(503 if sick else 200)
        self.send_header("X-Served-By", socket.gethostname())
        self.end_headers()
        self.wfile.write(f"scheme={self.headers.get('X-Forwarded-Proto')}\n".encode())


http.server.ThreadingHTTPServer(("", 8000), App).serve_forever()
E
systemd-run -q --unit duka python3 /srv/duka/app.py
for _ in $(seq 225); do nc -z localhost 8000 && exit 0; sleep 0.2; done
exit 1
