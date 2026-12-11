"""One-command runner for the paper-1 pipeline.

    <python> -I repro/run_all.py            run every step in order (no network access)
    <python> -I repro/run_all.py 3 8        run only the steps whose number starts with 3 or 8
    <python> -I repro/run_all.py --download let step 1 fetch missing MAST coadds first

Each step is run as its own process with the same interpreter and -I; the first failure stops the run
with a non-zero exit code. Final products: paper1_numbers.json, paper1_numbers.md, repro/out/figures/.
"""
import sys, subprocess, pathlib, time

HERE = pathlib.Path(__file__).resolve().parent
STEPS = ["01_fetch.py", "02_cutouts.py", "03_photometry.py", "03b_first_version.py", "04_visits.py", "05_variability.py",
         "06_gaia_distance.py", "06b_archive.py", "07_figures.py", "08_numbers.py"]


def main():
    args = sys.argv[1:]; only = [a for a in args if not a.startswith("--")]; t00 = time.time()
    for s in STEPS:
        if only and not any(s.startswith(o.zfill(2)) or s.startswith(o) for o in only): continue
        extra = ["--download"] if (s.startswith("01") and "--download" in args) else []
        print(f"\n=== {s} ===", flush=True); t0 = time.time()
        r = subprocess.run([sys.executable, "-I", str(HERE / s)] + extra, cwd=HERE.parent)
        if r.returncode != 0:
            print(f"\nFAILED in {s} (exit {r.returncode})"); sys.exit(r.returncode)
        print(f"--- {s} done in {time.time() - t0:.0f} s", flush=True)
    print(f"\nAll steps finished in {time.time() - t00:.0f} s. See paper1_numbers.md")

if __name__ == "__main__":
    main()
