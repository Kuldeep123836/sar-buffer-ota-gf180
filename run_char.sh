#!/bin/sh
# Regenerate the gm/ID lookup tables for both device types.
cd "$(dirname "$0")/sim" || exit 1
rm -f ?mos_L*
ngspice -b ../gmid_nmos.spice
ngspice -b ../gmid_pmos.spice
for f in ?mos_L*; do mv "$f" "$f.txt"; done
ls
