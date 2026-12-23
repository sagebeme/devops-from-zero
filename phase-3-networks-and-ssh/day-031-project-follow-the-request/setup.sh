#!/usr/bin/env bash
# web-02 runs a small site with a broken page. web-01 knows it as shop.duka.test.
if [ "$(hostname)" = web-01 ]; then
  echo "$(getent hosts web-02 | awk '{print $1}') shop.duka.test" >> /etc/hosts
  exit
fi
mkdir -p /srv/duka && cat > /srv/duka/site.py <<'E'
import http.server


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response({"/": 200, "/broken": 503, "/plain": 200}.get(self.path, 404))
        if self.path != "/plain":
            self.send_header("X-Served-By", "web-02")
        self.end_headers()
        self.wfile.write(b"Duka Letu\n")


http.server.ThreadingHTTPServer(("", 8000), Site).serve_forever()
E
systemd-run -q --unit site python3 /srv/duka/site.py
systemd-run -q --unit site80 python3 -m http.server 80 --directory /srv/duka
for port in 80 8000; do for _ in $(seq 225); do nc -z localhost "$port" && break; sleep 0.2; done; done
