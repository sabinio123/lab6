"""Sprawdza komunikację z usługą train po nazwie DNS w sieci Compose
i udostępnia katalog z wynikami na porcie 8080.
"""
import time
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path("/app/wyniki")
ROOT.mkdir(exist_ok=True)
url = "http://train:5000/status"

for attempt in range(1, 31):
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            message = response.read().decode("utf-8")
            print(f"Komunikacja z usluga train udana (train:5000): {message}", flush=True)
            break
    except Exception as exc:
        print(f"Oczekiwanie na train (proba {attempt}/30): {exc}", flush=True)
        time.sleep(2)
else:
    raise RuntimeError("Nie udalo sie polaczyc z usluga train pod nazwa train.")

os.chdir("/app/wyniki")
print("Serwer wynikow dostepny na porcie 8080.", flush=True)
ThreadingHTTPServer(("0.0.0.0", 8080), SimpleHTTPRequestHandler).serve_forever()
