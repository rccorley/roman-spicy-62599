"""Cached one-off download of MAST Roman products. Never re-fetches; >=2.5 s between requests.
Usage: python mast_get.py FILENAME [FILENAME...]   -> data/raw/mast/FILENAME
"""
import sys, time, pathlib, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/"
def get(name):
    out = ROOT / "data/raw/mast" / name
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists(): return out
    tmp = out.with_suffix(out.suffix + ".part")
    req = urllib.request.Request(URL + name, headers={"User-Agent": "research-script"})
    with urllib.request.urlopen(req, timeout=600) as r, open(tmp, "wb") as f:
        while (b := r.read(1 << 20)): f.write(b)
    tmp.rename(out); time.sleep(2.5); return out
if __name__ == "__main__":
    for n in sys.argv[1:]:
        try: print(get(n).name, "ok")
        except Exception as e: print(n, "FAILED", repr(e)); time.sleep(2.5)
