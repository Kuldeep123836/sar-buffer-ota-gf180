#!/usr/bin/env python3
"""Run the SAR ADC input buffer over every PVT corner and check the corner limits.

Uses the two netlists Xschem writes (click Netlist in both testbenches first):
    sim/sar_ota_tb_loop.spice   loop gain, phase margin
    sim/sar_ota_tb.spice        error, step response, noise, supply current

Usage, from the project folder:
    python3 run_corners.py --test     one typical case only
    python3 run_corners.py --typical  typical case over 0.2 to 2.2 V, against the typical targets
    python3 run_corners.py            all 135 cases
    python3 run_corners.py --jobs 2   run only 2 cases at the same time

Writes corners/corners.csv and corners/summary.txt.
"""
import concurrent.futures as cf
import csv
import itertools
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

# ---------------- what to run ----------------
MOS = ["typical", "ss", "ff", "fs", "sf"]
TEMPS = [-40, 27, 125]                 # deg C
SUPPLIES = [3.135, 3.3, 3.465]         # V, 3.3 V +/- 5 %
RC = ["typical", "ss", "ff"]           # Cc and Rz: typical, both large, both small
TYPICAL = "--typical" in sys.argv       # typical case over the full 0.2 to 2.2 V
VLO, VHI = (0.2, 2.2) if TYPICAL else (0.3, 1.9)   # V, signal range
VMID = 1.65                            # V, input for loop gain and noise
HALF_LSB = 244e-6                      # V, half an LSB of 2.0 V / 4096
LSB_MV = 2000 / 4096                   # mV

# column, text, limit, "min" (must be at least) or "max" (must be at most)
LIMITS = [
    ("gain_db",   "DC gain, mid input (dB)",      78.3, "min"),
    ("ugf_mhz",   "Unity-gain frequency (MHz)",    7.2, "min"),
    ("pm_deg",    "Phase margin (deg)",           55.0, "min"),
    ("tset_rise", "Settling, rising step (ns)",  300.0, "max"),
    ("tset_fall", "Settling, falling step (ns)", 300.0, "max"),
    ("noise_uv",  "Noise (uV rms)",              141.0, "max"),
    ("power_uw",  "Power, largest (uW)",         500.0, "max"),
]
# reported without a limit; the second word says which end is the worst
REPORTED = [
    ("err_lsb",      f"Error change, {VLO} to {VHI} V (LSB)",  "high"),
    ("i5_min_ua",    "Lowest tail current (uA)",          "low"),
    ("slew_rise",    "Slew, rising (V/us)",               "low"),
    ("slew_fall",    "Slew, falling (V/us)",              "low"),
    ("over_rise_mv", "Overshoot, rising step (mV)",       "high"),
    ("over_fall_mv", "Undershoot, falling step (mV)",     "high"),
    ("gm_db",        "Gain margin (dB)",                  "low"),
    ("gain_lo_db",   f"DC gain at {VLO} V input (dB)",       "low"),
    ("gain_hi_db",   f"DC gain at {VHI} V input (dB)",       "low"),
]
if TYPICAL:
    LIMITS = [
        ("gain_db",   "DC gain, mid input (dB)",      84.0, "min"),
        ("ugf_mhz",   "Unity-gain frequency (MHz)",   15.0, "min"),
        ("pm_deg",    "Phase margin (deg)",           60.0, "min"),
        ("tset_rise", "Settling, rising step (ns)",  300.0, "max"),
        ("tset_fall", "Settling, falling step (ns)", 300.0, "max"),
        ("slew_rise", "Slew, rising (V/us)",          22.2, "min"),
        ("noise_uv",  "Noise (uV rms)",              141.0, "max"),
        ("err_lsb",   "Error change over range (LSB)", 1.0, "max"),
        ("power_uw",  "Power, largest (uW)",         500.0, "max"),
    ]
    REPORTED = [r for r in REPORTED if r[0] not in ("err_lsb", "slew_rise")]
KEYS = ["mos", "temp_c", "vdd", "rc"]

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "corners")

# ---------------- simulation commands ----------------
LOOP_CONTROL = f""".control
set num_threads=1
set wr_singlescale
set numdgt=12
ac dec 50 1 1G
let re = real(v(out))
let im = imag(v(out))
wrdata mid.txt re im
alter vinp dc = {VLO}
ac dec 1 1 10
let re = real(v(out))
let im = imag(v(out))
wrdata low.txt re im
alter vinp dc = {VHI}
ac dec 1 1 10
let re = real(v(out))
let im = imag(v(out))
wrdata high.txt re im
quit
.endc"""

# rising edge starts at 50 ns, falling edge at 1051 ns
T_RISE, T_FALL, T_END = 50e-9, 1051e-9, 2.05e-6
PULSE = f"pulse({VLO} {VHI} 50n 1n 1n 1u 4u)"
TB_CONTROL = f""".options reltol=1e-5
.control
set num_threads=1
set wr_singlescale
set numdgt=12
save all @m.x1.xm5.m0[id]
dc vinp {VLO} {VHI} 0.05
let err = v(out)-v(net2)
let i5 = @m.x1.xm5.m0[id]
let isup = -i(vdd)
wrdata dc.txt err i5 isup
tran 0.5n {T_END}
wrdata tran.txt v(out)
noise v(out) vinp dec 20 1 1G
print onoise_total
quit
.endc"""


def build(template, control, mos, temp, vdd, rc, vinp):
    """Put one corner into a netlist that Xschem wrote."""
    text = open(template).read()
    block = re.search(r"\*\*\*\* begin user architecture code\n(.*?)"
                      r"\*\*\*\* end user architecture code", text, re.S)
    if not block:
        sys.exit(f"{template}: no simulation code block found. Click Netlist in Xschem again.")
    old = block.group(1)
    include = re.search(r"^\.include .*$", old, re.M)
    lib = re.search(r"^\.lib\s+(\S+)\s+\S+", old, re.M)
    if not include or not lib:
        sys.exit(f"{template}: the .include or .lib line is missing.")
    lib = lib.group(1)
    tag = "typical" if rc == "typical" else rc
    new = "\n".join([include.group(0),
                     f".lib {lib} {mos}",
                     f".lib {lib} mimcap_{tag}",
                     f".lib {lib} res_{tag}",
                     f".temp {temp}", control, ""])
    text = text.replace(old, new)
    text, n1 = re.subn(r"^Vdd net1 0 .*$", f"Vdd net1 0 {vdd}", text, flags=re.M)
    text, n2 = re.subn(r"^Vinp net2 0 .*$", f"Vinp net2 0 {vinp}", text, flags=re.M)
    if n1 != 1 or n2 != 1:
        sys.exit(f"{template}: expected one Vdd on net1 and one Vinp on net2.")
    return text


def simulate(folder, name, text):
    path = os.path.join(folder, name)
    with open(path, "w") as f:
        f.write(text)
    # one thread per ngspice: several cases already run side by side
    env = dict(os.environ, OMP_NUM_THREADS="1")
    run = subprocess.run(["ngspice", "-b", name], cwd=folder, text=True, env=env,
                         stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, timeout=300)
    return run.stdout


def table(path):
    rows = []
    for line in open(path):
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass                                    # header line
    return rows


# ---------------- measurements ----------------
def loop_numbers(rows):
    """Gain, UGF, phase margin, gain margin. The signal enters the inverting input."""
    f = [r[0] for r in rows]
    h = [complex(r[1], r[2]) for r in rows]
    db = [20 * math.log10(abs(x)) for x in h]
    ph, prev = [], None                             # phase of -out, without jumps
    for x in h:
        p = math.degrees(math.atan2(-x.imag, -x.real))
        while prev is not None and p - prev > 180:
            p -= 360
        while prev is not None and p - prev < -180:
            p += 360
        ph.append(p)
        prev = p
    ugf = pm = gm = float("nan")
    for i in range(1, len(f)):
        if db[i - 1] > 0 >= db[i]:
            k = db[i - 1] / (db[i - 1] - db[i])
            ugf = f[i - 1] * (f[i] / f[i - 1]) ** k
            pm = 180 + ph[i - 1] + k * (ph[i] - ph[i - 1])
            break
    for i in range(1, len(f)):
        if ph[i - 1] > -180 >= ph[i]:
            k = (ph[i - 1] + 180) / (ph[i - 1] - ph[i])
            gm = -(db[i - 1] + k * (db[i] - db[i - 1]))
            break
    return db[0], ugf / 1e6, pm, gm


def crossing(t, v, level, rising):
    for i in range(1, len(t)):
        a, b = v[i - 1], v[i]
        if (a < level <= b) if rising else (a > level >= b):
            return t[i - 1] + (level - a) / (b - a) * (t[i] - t[i - 1])
    return float("nan")


def step_numbers(rows, start, stop, rising):
    """Settling to +/- half an LSB (both band edges), slew, overshoot."""
    part = [r for r in rows if start <= r[0] <= stop]
    t, v = [r[0] for r in part], [r[1] for r in part]
    final, target = v[-1], (VHI if rising else VLO)
    # an output that is still moving, or far from the input, has not settled
    early = min(range(len(t)), key=lambda i: abs(t[i] - (stop - 100e-9)))
    if abs(v[early] - final) > HALF_LSB or abs(final - target) > 0.02:
        tset = float("inf")
    else:
        last = max((i for i in range(len(v)) if abs(v[i] - final) > HALF_LSB), default=0)
        a, b = abs(v[last] - final), abs(v[last + 1] - final)
        tset = (t[last] + (a - HALF_LSB) / (a - b) * (t[last + 1] - t[last]) - start) * 1e9
    lo, hi = VLO + 0.4, VHI - 0.4                   # middle of the ramp
    if rising:
        dt = crossing(t, v, hi, True) - crossing(t, v, lo, True)
        over = max(v) - final
    else:
        dt = crossing(t, v, lo, False) - crossing(t, v, hi, False)
        over = final - min(v)
    return tset, (hi - lo) / dt * 1e-6, over * 1e3


def one_case(case):
    mos, temp, vdd, rc = case
    row = dict(zip(KEYS, case))
    folder = tempfile.mkdtemp(prefix="corner_")
    log, begin = "", time.time()
    try:
        log = simulate(folder, "loop.spice", build(
            os.path.join(ROOT, "sim", "sar_ota_tb_loop.spice"), LOOP_CONTROL,
            mos, temp, vdd, rc, f"dc {VMID} ac 0"))
        row["gain_db"], row["ugf_mhz"], row["pm_deg"], row["gm_db"] = \
            loop_numbers(table(os.path.join(folder, "mid.txt")))
        for name, key in (("low", "gain_lo_db"), ("high", "gain_hi_db")):
            r = table(os.path.join(folder, name + ".txt"))[0]
            row[key] = 20 * math.log10(math.hypot(r[1], r[2]))

        log += simulate(folder, "tb.spice", build(
            os.path.join(ROOT, "sim", "sar_ota_tb.spice"), TB_CONTROL,
            mos, temp, vdd, rc, f"dc {VMID} ac 1 {PULSE}"))
        dc = table(os.path.join(folder, "dc.txt"))
        err = [r[1] * 1e3 for r in dc]
        row["err_lsb"] = (max(err) - min(err)) / LSB_MV
        row["err_lo_mv"], row["err_hi_mv"] = err[0], err[-1]
        row["i5_min_ua"] = min(r[2] for r in dc) * 1e6
        row["power_uw"] = max(r[3] for r in dc) * vdd * 1e6
        tr = table(os.path.join(folder, "tran.txt"))
        row["tset_rise"], row["slew_rise"], row["over_rise_mv"] = \
            step_numbers(tr, T_RISE, T_FALL - 1e-9, True)
        row["tset_fall"], row["slew_fall"], row["over_fall_mv"] = \
            step_numbers(tr, T_FALL, T_END, False)
        m = re.search(r"onoise_total\s*=\s*(\S+)", log)
        row["noise_uv"] = float(m.group(1)) * 1e6
        row["status"] = "ok"
    except Exception as e:                          # keep going, but say so
        row["status"] = f"failed: {type(e).__name__} {e}"
        keep = os.path.join(OUT, "failed_%s_%s_%s_%s.log" % case)
        with open(keep, "w") as f:
            f.write(log)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    row["seconds"] = time.time() - begin
    return row


def misses(row):
    bad = []
    for key, _, limit, kind in LIMITS:
        x = row.get(key, float("nan"))
        if not (x >= limit if kind == "min" else x <= limit):
            bad.append(key)
    return bad


def corner_name(r):
    return f"{r['mos']}, {r['temp_c']} C, {r['vdd']} V, Cc/Rz {r['rc']}"


def summary(rows):
    good = [r for r in rows if r["status"] == "ok"]
    lines = [f"{len(rows)} cases, {len(good)} finished, {len(rows) - len(good)} failed to run", ""]
    if not good:
        return "\n".join(lines)
    lines.append(f"{'Parameter':36}{'limit':>9}{'worst':>10}  {'':6}  worst case")
    for key, text, limit, kind in LIMITS:
        w = (min if kind == "min" else max)(good, key=lambda r: r[key])
        n = sum(key in misses(r) for r in good)
        verdict = "pass" if n == 0 else f"{n} MISS"
        sign = ">=" if kind == "min" else "<="
        lines.append(f"{text:36}{sign + str(limit):>9}{w[key]:10.2f}  {verdict:7} {corner_name(w)}")
    lines += ["", "Reported only"]
    for key, text, end in REPORTED:
        vals = [r for r in good if not math.isnan(r[key])]
        if not vals:
            continue
        w = (min if end == "low" else max)(vals, key=lambda r: r[key])
        lines.append(f"{text:45}{w[key]:10.2f}  {'':7} {corner_name(w)}")
    bad = [r for r in rows if r["status"] != "ok" or misses(r)]
    if bad:
        lines += ["", "Cases that miss a limit or did not run"]
        for r in bad:
            why = ", ".join(misses(r)) if r["status"] == "ok" else r["status"]
            lines.append(f"  {corner_name(r)}: {why}")
    return "\n".join(lines)


def main():
    if not shutil.which("ngspice"):
        sys.exit("ngspice was not found.")
    os.makedirs(OUT, exist_ok=True)
    test = TYPICAL or "--test" in sys.argv
    for name in os.listdir(OUT):                    # logs of an earlier run
        if name.startswith("failed_"):
            os.remove(os.path.join(OUT, name))
    cases = [("typical", 27, 3.3, "typical")] if test else \
        list(itertools.product(MOS, TEMPS, SUPPLIES, RC))
    workers = max(1, (os.cpu_count() or 2) // 2)
    if "--jobs" in sys.argv:
        workers = max(1, int(sys.argv[sys.argv.index("--jobs") + 1]))
    print(f"{len(cases)} cases, {min(workers, len(cases))} at a time", flush=True)
    rows, start = [], time.time()
    with cf.ThreadPoolExecutor(workers) as pool:
        jobs = [pool.submit(one_case, c) for c in cases]
        for n, job in enumerate(cf.as_completed(jobs), 1):      # printed as they finish
            row = job.result()
            rows.append(row)
            note = row["status"] if row["status"] != "ok" else \
                ("misses " + ", ".join(misses(row)) if misses(row) else "ok")
            print(f"[{n}/{len(cases)}] {corner_name(row)}: {note}  ({row['seconds']:.0f} s)", flush=True)
    rows.sort(key=lambda r: cases.index(tuple(r[k] for k in KEYS)))
    print(f"total {time.time() - start:.0f} s")
    text = summary(rows)
    print("\n" + text)
    if test:
        print()
        for k, v in rows[0].items():
            print(f"  {k:14}{v:.4g}" if isinstance(v, float) else f"  {k:14}{v}")
        if TYPICAL:
            with open(os.path.join(OUT, "typical.txt"), "w") as f:
                f.write(text + "\n")
            print("\nSaved corners/typical.txt")
        return
    cols = KEYS + [l[0] for l in LIMITS] + [r[0] for r in REPORTED] + \
        ["err_lo_mv", "err_hi_mv", "misses", "status"]
    with open(os.path.join(OUT, "corners.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.5g}" if isinstance(v, float) and k != "vdd" else v)
                        for k, v in dict(r, misses=" ".join(misses(r))).items()})
    with open(os.path.join(OUT, "summary.txt"), "w") as f:
        f.write(text + "\n")
    print(f"\nSaved corners/corners.csv and corners/summary.txt")


if __name__ == "__main__":
    main()
