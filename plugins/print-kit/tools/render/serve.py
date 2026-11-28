"""Serves the workspace for render.html and saves the PNGs it posts.

    python3 ${CLAUDE_PLUGIN_ROOT}/tools/render/serve.py      # from the workspace root

Port from $PORT (Portless sets it), else a free one; 127.0.0.1 only. Open
http://127.0.0.1:<port>/render.html?project=<project>&all=1 to render every shot in
<project>/makerworld/render.json into <project>/makerworld/renders/.
"""

import base64
import http.server
import json
import os
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path.cwd()


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def translate_path(self, path):
        if path.split("?", 1)[0] == "/render.html":
            return str(HERE / "render.html")
        return super().translate_path(path)

    def do_POST(self):
        if self.path != "/save":
            self.send_error(404)
            return
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        project, name = body["project"], body["name"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", project) or not re.fullmatch(r"[a-z0-9-]+", name):
            self.send_error(400, "bad name")
            return
        if not (ROOT / project).is_dir():
            self.send_error(404, "no such project")
            return
        out = ROOT / project / "makerworld" / "renders"
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{name}.png").write_bytes(base64.b64decode(body["png"].split(",", 1)[1]))
        print(f"saved {project}/makerworld/renders/{name}.png", flush=True)
        self.send_response(204)
        self.end_headers()

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("PORT", "0"))), Handler)
    print(f"http://127.0.0.1:{server.server_address[1]}/render.html?project=<project>", flush=True)
    server.serve_forever()
