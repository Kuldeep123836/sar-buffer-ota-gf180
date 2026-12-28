# gm/ID characterisation of the GF180MCU 3.3 V devices

These tables were used to size the OTA. Run all commands from the project
folder, not from `docs/`.

The two sweep decks contain absolute paths to the PDK. Do step 1 of the main
[README](../README.md) first.

## Environment

Reproducing the tables requires these versions. Others give slightly
different numbers.

| Tool | Version |
|---|---|
| ngspice | 45.2 |
| Xschem | V3.4.8RC |
| PDK | gf180mcuD, volare 0fe599b2afb6708d281543108caf8310912f54af |
| Python | 3.14.4 |
| numpy | 2.5.5 |

Models: `~/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice`,
`typical` section.

## gm/ID characterisation

Identical conditions for both device types:

| | |
|---|---|
| Devices | nfet_03v3, pfet_03v3 |
| W | 10 um, fixed |
| L | 0.28, 0.5, 1, 2, 4 um |
| abs(VDS) | 1.65 V |
| VBS | 0 -- body tied to source |
| Corner | typical |
| Temperature | 27 C |
| Sweep | abs(VGS) 0 to 3.3 V, 10 mV steps, 331 points |

Seven columns per file:

    v-sweep  gm  id  gds  cgg  vdsat  vth

`v-sweep` is the gate node voltage. For the PMOS,
abs(VGS) = 3.3 - v-sweep. All columns are positive for both device
types; check.py verifies this rather than assuming it.

## Files

| File | Role |
|---|---|
| gmid_nmos.spice | NMOS sweep deck |
| gmid_pmos.spice | PMOS sweep deck |
| run_char.sh | Regenerates all ten tables |
| gmid.py | Lookup, CSV export, plots |
| check.py | Ten verification checks on the raw data |
| xschemrc | PDK paths and netlist_dir |
| nmos_char.sch | Schematic testbench, kept for interactive probing |
| sim/ | Generated tables -- regenerable |
| tables/ | Derived CSVs and plots -- regenerable |

Only the decks and scripts are source. Everything in sim/ and tables/
rebuilds in about ten seconds.

## Regenerating

    ./run_char.sh        # ten tables into sim/
    python3 check.py     # verify them
    python3 gmid.py      # CSVs and plots into tables/

## Device parameters, measured

|  | NMOS | PMOS |
|---|---|---|
| Subthreshold factor n | 1.386 | 1.43 |
| Subthreshold slope | 82.5 mV/dec | 85.0 mV/dec |
| Max gm/ID | 27.9 /V | 27.1 /V |
| Vth at L = 0.28 um | 0.623 V | 0.725 V |
| Vdsat weak-inversion floor | 38 to 49 mV | 34 to 47 mV |

Foundry datasheet gives Vth0 = 0.63 V and 0.73 V at 10/0.28. Our
measurements agree to within 1.1%.

Vth is non-monotonic in length, peaking at L = 0.5 um. That is the
reverse short-channel effect from halo implants.

Mismatch coefficients, read from the PDK subcircuit wrapper:
AVT = 7.148 mV.um for a pair, 5.06 mV.um per device; current factor
0.70 %.um. The area used is (L - 150 nm) by (W + 100 nm), not the drawn
size, so short devices mismatch worse than drawn area suggests.

## Limitations

- Typical corner only for these tables. The OTA itself was simulated at 135 corners.
- One drain voltage only, 1.65 V. gm/gds and VA shift with VDS.
- One temperature only, 27 C.
- VBS = 0 throughout. Valid here because every device has its source on
  a rail, or -- for the PMOS input pair -- its own n-well tied to the
  common source node. A floating-source NMOS pair would need separate
  characterisation.
- Minimum drawn L is 0.28 um, minimum W 0.22 um.
