"""Run: python server.py  (serves the games and saves drawings into ./drawings)"""
import time, webbrowser
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        if self.path != "/save" or self.headers.get("Content-Type") != "image/png" or not 0 < n < 30_000_000:
            return self.send_error(400)
        folder = ROOT / "drawings"
        folder.mkdir(exist_ok=True)
        name = f"drawing-{time.time_ns() // 1_000_000}.png"
        (folder / name).write_bytes(self.rfile.read(n))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(name.encode())

server = ThreadingHTTPServer(("127.0.0.1", 8000), partial(Handler, directory=str(ROOT)))
print("Games at http://localhost:8000  (Ctrl+C to stop)")
webbrowser.open("http://localhost:8000")
server.serve_forever()
