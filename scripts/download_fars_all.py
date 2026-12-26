# -*- coding: utf-8 -*-
"""round-017 · 下载 FARS 2000-2024 全国 CSV zip 到缓存并核对历年字段。"""
import urllib.request, os, sys, ssl, zipfile, csv, io, concurrent.futures, time
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
BASE = os.path.dirname(os.path.abspath(__file__))
cache = os.path.join(BASE, "_cache_round017")
os.makedirs(cache, exist_ok=True)
ctx = ssl.create_default_context()

def dl(year):
    path = os.path.join(cache, f"FARS{year}NationalCSV.zip")
    if os.path.exists(path) and os.path.getsize(path) > 1000000:
        return year, "cached", os.path.getsize(path)
    url = f"https://static.nhtsa.gov/nhtsa/downloads/FARS/{year}/National/FARS{year}NationalCSV.zip"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180, context=ctx) as r:
                data = r.read()
            open(path, "wb").write(data)
            return year, "ok", len(data)
        except Exception as e:
            err = f"{type(e).__name__}: {e}"
            time.sleep(2)
    return year, "ERR " + err, 0

t0 = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for yr, st, sz in ex.map(dl, range(2000, 2025)):
        print(yr, st, sz, flush=True)
print("download done %.1fs" % (time.time() - t0))

for year in range(2000, 2025):
    path = os.path.join(cache, f"FARS{year}NationalCSV.zip")
    if not os.path.exists(path):
        print(year, "MISSING")
        continue
    with zipfile.ZipFile(path) as z:
        accs = [n for n in z.namelist() if n.lower().endswith("accident.csv")]
        if not accs:
            print(year, "NO ACCIDENT")
            continue
        with z.open(accs[0]) as f:
            head = next(csv.reader(io.TextIOWrapper(f, encoding="latin-1")))
        need = ["WRK_ZONE", "FATALS", "HARM_EV", "FUNC_SYS", "RUR_URB", "LGT_COND", "TYP_INT", "RELJCT1", "RELJCT2"]
        print(year, "cols=%d" % len(head), "WRK_ZONE" if "WRK_ZONE" in head else "no_WRK_ZONE",
              "missing:", [c for c in need if c not in head])
