"""Uruchamia trening i ewaluację, a następnie udostępnia status po HTTP."""
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

def run_step(script_name):
    print(f"\\n===== ETAP: {script_name} =====", flush=True)
    subprocess.run([sys.executable, script_name], check=True)

run_step("train.py")
run_step("evaluate.py")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/status"):
            body = b"TRAIN_PIPELINE_OK: training and evaluation completed"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404)

    def log_message(self, fmt, *args):
        print("HTTP:", fmt % args, flush=True)

print("Pipeline zakonczony. Serwer statusu nasluchuje na porcie 5000.", flush=True)
HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
