import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, DEMO, PORT
from .web import PAGINA
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8"); self.send_response(code)
        self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(data)))
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGINA, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1738", "porta": 17380}))
        elif self.path == "/api/demo": self._send(200, json.dumps(analyze(DEMO), indent=2))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/track": self._send(404, json.dumps({"error": "not found"})); return
        try:
            body = self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 1_000_000))
            self._send(200, json.dumps(analyze(json.loads(body)), indent=2))
        except Exception as e: self._send(400, json.dumps({"error": str(e)}))
def serve():
    print(f"ARA 1738 Golf Handicap Tracker at http://127.0.0.1:{PORT}/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
