#!/usr/bin/env python3
"""gm/ID lookup tables for gf180mcuD 3.3 V devices.

Reads sim/{n,p}mos_L*.txt from run_char.sh
(columns: v-sweep gm id gds cgg vdsat vth).
Characterisation: W = 10 um, |VDS| = 1.65 V, VBS = 0, typical, 27 C.

  python3 gmid.py                 write tables/ and print a sample
  >>> import gmid
  >>> gmid.table("pmos", 8.5)
  >>> gmid.lookup("pmos", "1000n", 8.5)
"""
import csv
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIM = ROOT / "sim"
OUT = ROOT / "tables"
W_CHAR_UM = 10.0
VDD = 3.3
NCOL = 7
LENGTHS = ["0280n", "0500n", "1000n", "2000n", "4000n"]
L_UM = {"0280n": 0.28, "0500n": 0.5, "1000n": 1.0, "2000n": 2.0, "4000n": 4.0}

PANELS = [("id_w",   "ID/W  (uA/um)",    True),
          ("gm_gds", "gm/gds",           True),
          ("ft",     "fT  (MHz)",        True),
          ("va",     "VA = ID/gds  (V)", True),
          ("vgs",    "|VGS|  (V)",       False),
          ("vdsat",  "Vdsat  (V)",       False),
          ("vth",    "|Vth|  (V)",       False)]
KEYS = [p[0] for p in PANELS]
PLOT_LO, PLOT_HI = 3.0, 25.0
_cache = {}


def load(device, length):
    if (device, length) in _cache:
        return _cache[(device, length)]
    r = np.loadtxt(SIM / f"{device}_L{length}.txt", skiprows=1)
    if r.shape[1] != NCOL:
        raise ValueError(f"{device} {length}: expected {NCOL} columns, found"
                         f" {r.shape[1]} - rerun run_char.sh")
    vg, gm, idd, gds, cgg, vdsat, vth = (r[:, i] for i in range(NCOL))
    for name, col in (("gm", gm), ("id", idd), ("gds", gds), ("cgg", cgg),
                      ("vdsat", vdsat), ("vth", vth)):
        if np.any(col <= 0):
            raise ValueError(f"{device} {length}: {name} not strictly"
                             " positive - sign convention changed,"
                             " run check.py")
    d = {"gm_id":  gm / idd,
         "vgs":    vg if device == "nmos" else VDD - vg,
         "id_w":   idd / W_CHAR_UM * 1e6,
         "gm_gds": gm / gds,
         "va":     idd / gds,
         "ft":     gm / (2 * np.pi * cgg) / 1e6,
         "vdsat":  vdsat,
         "vth":    vth}
    k = int(np.argmax(d["gm_id"]))
    d = {n: v[k:] for n, v in d.items()}
    _cache[(device, length)] = d
    return d


def lookup(device, length, gm_id):
    """Interpolate at a target gm/ID. None if outside the measured range."""
    t = load(device, length)
    g = t["gm_id"]
    if not (g.min() <= gm_id <= g.max()):
        return None
    x = g[::-1]
    out = {"device": device, "L": length, "L_um": L_UM[length], "gm_id": gm_id}
    for k in KEYS:
        out[k] = float(np.interp(gm_id, x, t[k][::-1]))
    return out


def table(device, gm_id):
    print(f"\n{device}  at  gm/ID = {gm_id} 1/V")
    print(f"{'L':>7} {'|VGS|':>7} {'Vdsat':>7} {'|Vth|':>7} {'ID/W':>17}"
          f" {'gm/gds':>8} {'VA':>8} {'fT':>13}")
    for L in LENGTHS:
        r = lookup(device, L, gm_id)
        if r is None:
            print(f"{L:>7}   outside measured range")
            continue
        print(f"{L:>7} {r['vgs']:>7.3f} {r['vdsat']:>7.3f} {r['vth']:>7.3f}"
              f" {r['id_w']:>11.4f} uA/um {r['gm_gds']:>8.0f}"
              f" {r['va']:>7.1f}V {r['ft']:>9.1f} MHz")


def export(lo=4.0, hi=25.0, step=0.25):
    OUT.mkdir(exist_ok=True)
    for dev in ("nmos", "pmos"):
        p, n = OUT / f"gmid_{dev}.csv", 0
        with open(p, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["L_um", "gm_id"] + KEYS)
            for L in LENGTHS:
                for g in np.arange(lo, hi + step / 2, step):
                    r = lookup(dev, L, float(g))
                    if r is None:
                        continue
                    w.writerow([r["L_um"], f"{g:.2f}"]
                               + [f"{r[k]:.5g}" for k in KEYS])
                    n += 1
        print(f"wrote {p}  ({n} rows)")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    OUT.mkdir(exist_ok=True)
    fig, axes = plt.subplots(2, len(PANELS),
                             figsize=(3.3 * len(PANELS), 8.0))
    for row, dev in enumerate(("nmos", "pmos")):
        for col, (key, label, logy) in enumerate(PANELS):
            ax = axes[row][col]
            for L in LENGTHS:
                t = load(dev, L)
                m = (t["gm_id"] >= PLOT_LO) & (t["gm_id"] <= PLOT_HI)
                ax.plot(t["gm_id"][m], t[key][m], lw=1.4, label=f"{L_UM[L]}")
            if logy:
                ax.set_yscale("log")
            ax.set_xlim(PLOT_LO, PLOT_HI)
            ax.set_xlabel("gm/ID  (1/V)")
            ax.set_title(f"{dev.upper()}   {label}", fontsize=10)
            ax.grid(True, which="both", alpha=0.3, lw=0.5)
            if col == 0:
                ax.legend(title="L (um)", fontsize=8)
    fig.tight_layout()
    p = OUT / "gmid_curves.png"
    fig.savefig(p, dpi=110)
    print(f"wrote {p}")


if __name__ == "__main__":
    export()
    try:
        plot()
    except ImportError:
        print("matplotlib missing -> sudo apt install python3-matplotlib")
    for d in ("nmos", "pmos"):
        table(d, 8.5)
