"""Development server: serves site/ like http.server and also accepts POST /__save?name=<file>
(used by tests to save PDFs made in the browser into build/).  python tools/devserver.py [port]"""
import http.server, os, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE, OUT = os.path.join(ROOT, "site"), os.path.join(ROOT, "build")


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SITE, **k)

    def do_GET(self):
        if self.path.startswith("/__sleep"):          # lets a headless browser test hold the page's load event open
            import time
            ms = int(urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).get("ms", ["3000"])[0])
            time.sleep(ms / 1000)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"ok")
            return
        super().do_GET()

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        if u.path != "/__save":
            self.send_error(404)
            return
        name = os.path.basename(urllib.parse.parse_qs(u.query).get("name", ["out.pdf"])[0])
        data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, name), "wb").write(data)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"saved")


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8795
    http.server.ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
