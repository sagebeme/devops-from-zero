#!/usr/bin/env bash
# A practice app that shows the headers it got, and a page that's slow.
mkdir -p /srv/duka/static && cat > /srv/duka/kitchen.py <<'E'
import http.server
import json
import time


class Kitchen(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/slow":
            time.sleep(4)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({k.lower(): v for k, v in self.headers.items()} | {"path": self.path}).encode())

    def do_POST(self):
        self.rfile.read(int(self.headers["Content-Length"]))
        self.do_GET()


http.server.ThreadingHTTPServer(("127.0.0.1", 8000), Kitchen).serve_forever()
E
echo "Duka Letu logo" > /srv/duka/static/logo.txt
echo "<h1>Samahani, we'll be back in a minute</h1>" > /srv/duka/static/sorry.html
systemd-run -q --unit kitchen python3 /srv/duka/kitchen.py
for _ in $(seq 225); do nc -z localhost 8000 && break; sleep 0.2; done
