"""Isolated public synthetic probe. No credentials, shell, or arbitrary inputs."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import hashlib,json,os
from urllib.parse import urlsplit
def evidence():
    data=b"ACE-RENDER-PROBE-V1"
    return {"scope":"synthetic-only","sha256":hashlib.sha256(data).hexdigest(),"steps":["prepare","execute","verify"],"pass":True}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path=urlsplit(self.path).path
        if path not in ("/","/healthz","/probe"):
            self.send_error(404);return
        body=json.dumps({"status":"ok"} if path=="/healthz" else evidence()).encode()
        self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
if __name__=="__main__":
    HTTPServer(("0.0.0.0",int(os.environ.get("PORT","10000"))),Handler).serve_forever()
