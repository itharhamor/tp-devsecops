"""API REST - VERSION VULNERABLE (v0) - NE PAS UTILISER EN PRODUCTION.

Probleme volontaire : la cle API est ecrite en dur dans le code source.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEY = "***REMOVED***"
PORT = 80


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok"})
        elif self.path == "/api/info":
            self._send(200, {"service": "api", "api_key_configured": bool(API_KEY)})
        else:
            self._send(404, {"error": "not found"})


if __name__ == "__main__":
    print(f"API demarree sur le port {PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
