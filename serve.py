import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
with (ROOT / "vercel.json").open(encoding="utf-8") as config_file:
    routes = {
        route["source"]: route["destination"]
        for route in json.load(config_file).get("rewrites", [])
    }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_head(self):
        parsed_url = urlsplit(self.path)
        route = routes.get(parsed_url.path.rstrip("/") or "/")
        if route:
            self.path = route
            if parsed_url.query:
                self.path += "?" + parsed_url.query
        return super().send_head()


print("Open http://localhost:8000")
ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
