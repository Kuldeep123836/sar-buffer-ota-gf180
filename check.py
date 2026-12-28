#!/usr/bin/env python3
"""Verify the gm/ID characterisation data before any of it is trusted."""
import numpy as np
from pathlib import Path

SIM = Path(__file__).resolve().parent / "sim"
VDD = 3.3
NCOL = 7
LENGTHS = ["0280n", "0500n", "1000n", "2000n", "4000n"]
COLS = ("v-sweep", "gm", "id", "gds", "cgg", "vdsat", "vth")
KT_Q = 0.025852
DS_VTH = {"nmos": 0.63, "pmos": 0.73}      # datasheet Vth0 at 10/0.28
fails = []


def raw(dev, L):
    r = np.loadtxt(SIM / f"{dev}_L{L}.txt", skiprows=1)
    if r.shape[1] != NCOL:
        raise SystemExit(f"{dev} {L}: {r.shape[1]} columns, expected {NCOL}")
    return r


def sgn(a):
    if np.all(a > 0):
        return "all+"
    if np.all(a < 0):
        return "all-"
    return f"MIX({int(np.sum(a < 0))}neg)"


def gmid(dev, L):
    r = raw(dev, L)
    g = r[:, 1] / r[:, 2]
    return g, int(np.argmax(g)), r


def at(dev, L, target, col):
    g, k, r = gmid(dev, L)
    return float(np.interp(target, g[k:][::-1], r[k:, col][::-1]))


def hdr(t):
    print("\n" + "=" * 74 + f"\n{t}\n" + "=" * 74)


hdr("1  column signs, raw")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        s = [sgn(raw(dev, L)[:, i]) for i in range(NCOL)]
        print(f"  {dev} {L}  " + " ".join(f"{c}={x}" for c, x in zip(COLS, s)))
        for c, x in zip(COLS[1:], s[1:]):
            if x.startswith("MIX"):
                fails.append(f"{dev} {L}: {c} changes sign")

hdr("2  sweep range and direction")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        v = raw(dev, L)[:, 0]
        print(f"  {dev} {L}  {v[0]:.2f} -> {v[-1]:.2f} V"
              f"  {'rising' if v[-1] > v[0] else 'falling'}  n={v.size}")

hdr("3  VGS convention")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        v = raw(dev, L)[:, 0]
        vgs = v if dev == "nmos" else VDD - v
        print(f"  {dev} {L}  |VGS| {vgs.min():.3f} .. {vgs.max():.3f} V")
        if abs(vgs.min()) > 0.02 or abs(vgs.max() - VDD) > 0.02:
            fails.append(f"{dev} {L}: |VGS| does not span 0..3.3")

hdr("4  gm/ID ceiling -> subthreshold factor n")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        g, k, _ = gmid(dev, L)
        n = 1.0 / (g[k] * KT_Q)
        print(f"  {dev} {L}  peak {g[k]:.2f} 1/V  ->  n = {n:.3f}")
        if not 1.0 < n < 2.0:
            fails.append(f"{dev} {L}: n={n:.2f} implausible")

hdr("5  monotonic fall after the peak")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        g, k, _ = gmid(dev, L)
        bad = int(np.sum(np.diff(g[k:]) >= 0))
        print(f"  {dev} {L}  {g[k:].size} pts, {bad} non-decreasing")
        if bad:
            fails.append(f"{dev} {L}: {bad} non-monotonic steps")

hdr("6  usable gm/ID range vs the 4..25 export window")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        g, k, _ = gmid(dev, L)
        lo, hi = g[k:].min(), g[k:].max()
        print(f"  {dev} {L}  {lo:.2f} .. {hi:.2f}")
        if lo > 4.0 or hi < 25.0:
            fails.append(f"{dev} {L}: export window outside data"
                         f" {lo:.2f}..{hi:.2f}")

hdr("7  Vdsat weak-inversion floor")
for dev in ("nmos", "pmos"):
    for L in LENGTHS:
        g, k, r = gmid(dev, L)
        vd = r[k:, 5]
        print(f"  {dev} {L}  floor {vd.min()*1e3:.1f} mV"
              f"  = {vd.min()/KT_Q:.2f} kT/q,  max {vd.max():.3f} V")
        if not 0.02 < vd.min() < 0.10:
            fails.append(f"{dev} {L}: Vdsat floor {vd.min():.3f} V odd")

hdr("8  Vth against the foundry datasheet at L = 0.28 um")
for dev in ("nmos", "pmos"):
    vt, ds = at(dev, "0280n", 8.5, 6), DS_VTH[dev]
    err = 100 * (vt - ds) / ds
    print(f"  {dev}  measured {vt:.3f} V   datasheet {ds:.2f} V"
          f"   error {err:+.1f}%")
    if abs(err) > 5.0:
        fails.append(f"{dev}: Vth {err:+.1f}% off datasheet")

hdr("9  Vth vs length at gm/ID = 8.5")
for dev in ("nmos", "pmos"):
    print(f"  {dev}  " + "  ".join(f"{L}:{at(dev, L, 8.5, 6):.3f}"
                                   for L in LENGTHS))

hdr("10  hand arithmetic, nmos 0500n at VGS = 0.99")
v, gm, idd, gds, cgg, vd, vt = raw("nmos", "0500n")[99]
print(f"  vgs={v:.3f}  gm={gm:.4e}  id={idd:.4e}  gds={gds:.4e}")
print(f"  cgg={cgg:.4e}  vdsat={vd:.4f}  vth={vt:.4f}")
print(f"  gm/ID  = {gm/idd:.4f}")
print(f"  ID/W   = {idd/10*1e6:.4f} uA/um")
print(f"  gm/gds = {gm/gds:.1f}")
print(f"  VA     = {idd/gds:.1f} V")
print(f"  fT     = {gm/(2*np.pi*cgg)/1e6:.1f} MHz")
print(f"  Vov    = {v-vt:.4f} V  (compare Vdsat {vd:.4f})")

print("\n" + "=" * 74)
print(f"{len(fails)} PROBLEM(S)" if fails else "ALL CHECKS PASSED")
for f in fails:
    print("  - " + f)
print("=" * 74)
