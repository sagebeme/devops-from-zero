"""Day 41: A Robot Customer."""

FAKE = """
import http.server, json, sys
class Fake(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        ok = self.path != "/readyz"
        self.send_response(200 if ok else 503); self.end_headers()
        self.wfile.write(json.dumps([{"id": 1, "name": "Sugar", "price_kes": 0}]).encode())
http.server.ThreadingHTTPServer(("", 8100), Fake).serve_forever()
"""
SHOP = "http://localhost:8000"


def test_a_healthy_shop(server):
    assert server.run(f"python3 /work/check_shop.py {SHOP}").check().lines == ["ok healthz", "ok readyz", "ok products"]


def test_a_shop_that_only_looks_healthy(server):
    server.run("cat > fake.py; (python3 fake.py > /dev/null 2>&1 &)", stdin=FAKE).check()
    assert server.wait("nc -z localhost 8100", 5)
    result = server.run("python3 /work/check_shop.py http://localhost:8100")
    assert result.code == 1
    assert result.lines[0] == "ok healthz"
    assert result.lines[1].startswith("FAIL readyz: ") and "503" in result.lines[1]
    assert result.lines[2].startswith("FAIL products: "), "sugar for 0 shillings"


def test_no_shop_at_all(server):
    result = server.run("python3 /work/check_shop.py http://localhost:8101")
    assert result.code == 1
    assert [ln.split(":")[0] for ln in result.lines] == ["FAIL healthz", "FAIL readyz", "FAIL products"]


def test_export(server):
    server.run(f"DUKA_TOKEN=practice-only python3 /work/export_orders.py {SHOP} orders.csv").check()
    assert server.run("cat orders.csv").check().lines == [
        "order,product,quantity,total_kes", "1,Unga 2kg,2,320", "2,Milk 500ml,10,600", "3,Unga 2kg,4,640"]


def test_export_refused(server):
    result = server.run(f"DUKA_TOKEN=wrong python3 /work/export_orders.py {SHOP} no.csv")
    assert result.code == 1
    assert result.err.strip() and "Traceback" not in result.err
    assert server.run("test -e no.csv").code != 0


def test_kata_best_seller(server):
    server.run("cat > s.csv", stdin="order,product,quantity,total_kes\n1,Unga 2kg,2,320\n2,\"Milk, 500ml\",10,960\n3,Unga 2kg,4,640\n")
    assert server.run("python3 /work/kata.py s.csv").check().out == "Milk, 500ml 960\n"
