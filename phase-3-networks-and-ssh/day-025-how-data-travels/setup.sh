#!/usr/bin/env bash
# web-02: a small site with one slow page, and something that writes down UDP messages.
[ "$(hostname)" = web-02 ] || exit 0
mkdir -p /srv/duka
cat > /srv/duka/site.py <<'E'
import http.server
import time


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/slow":
            time.sleep(0.5)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Unga 2kg: KES 160\n")


http.server.ThreadingHTTPServer(("", 8000), Site).serve_forever()
E
systemd-run -q --unit site python3 /srv/duka/site.py
systemd-run -q --unit leaflets bash -c 'nc -u -l -k 5140 > /tmp/leaflets'
for _ in $(seq 225); do ss -tlnH | grep -q ':8000 ' && ss -ulnH | grep -q ':5140 ' && exit 0; sleep 0.2; done
exit 1
