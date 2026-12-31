#!/usr/bin/env python3
"""Descarga los microdatos públicos de FRONTUR y EGATUR (INE), enero 2023 - octubre 2026.
Download the public FRONTUR and EGATUR microdata (INE), January 2023 - October 2026.

Uso / usage:  python3 scripts/download_data.py
Los ficheros se guardan en data/raw/ (no se incluyen en el repositorio por su tamaño).
"""
import io, os, zipfile, urllib.request

BASE = "https://www.ine.es/ftp/microdatos"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
MONTHS = [(y, m) for y in (23, 24, 25, 26) for m in range(1, 13) if not (y == 26 and m > 10)]

def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        z.extractall(dest)

def main():
    for survey in ("frontur", "egatur"):
        dest = os.path.join(OUT, survey)
        os.makedirs(dest, exist_ok=True)
        for y, m in MONTHS:
            sub = os.path.join(dest, f"{m}_{y}")
            if os.path.isdir(sub) and os.listdir(sub):
                continue
            url = f"{BASE}/{survey}/datos_{m}_{y}.zip"
            print("GET", url)
            fetch(url, sub)
    print("Listo / done")

if __name__ == "__main__":
    main()
