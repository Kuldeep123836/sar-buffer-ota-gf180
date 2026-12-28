# SAR ADC input buffer in GF180MCU

A two-stage Miller OTA in unity-gain feedback. It drives the 2 pF sampling
capacitor of a 12-bit, 1 MSPS SAR ADC. A 2 V step settles to half an LSB in
188 ns after layout. The limit is 300 ns.

The full flow was done with open-source tools: sizing with gm/ID tables,
135 corner cases, Monte Carlo, layout, DRC, LVS, parasitic extraction and
post-layout simulation.

![Layout of the OTA](docs/plots/klayout_layout.png)

## Results

Typical process, 27 °C, 3.3 V, 2 pF load. One LSB is 0.488 mV.

| Parameter | Schematic | Layout | Limit | |
|---|---|---|---|---|
| DC gain | 93.45 dB | 93.34 dB | ≥ 84 dB | met |
| Unity-gain frequency | 20.4 MHz | 20.2 MHz | ≥ 15 MHz | met |
| Phase margin | 76.3° | 74.3° | ≥ 60° | met |
| Settling to 244 µV, 0.2 to 2.2 V | 170.5 ns | 188.0 ns | ≤ 300 ns | met |
| Settling to 244 µV, 2.2 to 0.2 V | 80.6 ns | 82.9 ns | ≤ 300 ns | met |
| Error change over the signal | 0.022 LSB | 0.037 LSB | ≤ 1 LSB | met |
| Noise | 108.3 µV rms | 109.2 µV rms | ≤ 141 µV rms | met |
| Power | 467 µW | 463 µW | ≤ 500 µW | met |
| Random offset, 1σ, 200 chips | 1.43 mV | 1.46 mV | ≤ 5 mV | met |
| PSRR at DC | 105.6 dB | 105.6 dB | ≥ 60 dB | met |
| CMRR at DC, 1.65 V input | 95.3 dB | 94.8 dB | ≥ 78.3 dB | met |
| CMRR at DC, 0.2 V input | 69.7 dB | 68.0 dB | ≥ 78.3 dB | missed |
| Slew rate, rising | 16.1 V/µs | 14.4 V/µs | ≥ 22.2 V/µs | missed |

The two misses are explained in the project report. Settling and total error
stay within their limits.

**Worst of 135 corner cases** (5 process corners, −40 / 27 / 125 °C,
3.3 V ± 5%, 3 settings of Cc and Rz, signal 0.3 to 1.9 V):

| Parameter | Schematic | Layout | Limit |
|---|---|---|---|
| DC gain | 91.8 dB | 91.6 dB | ≥ 78.3 dB |
| Unity-gain frequency | 14.7 MHz | 14.5 MHz | ≥ 7.2 MHz |
| Phase margin | 64.9° | 62.9° | ≥ 55° |
| Settling, rising | 172.2 ns | 188.4 ns | ≤ 300 ns |
| Settling, falling | 100.5 ns | 103.9 ns | ≤ 300 ns |
| Noise | 135.4 µV rms | 136.4 µV rms | ≤ 141 µV rms |
| Power | 493 µW | 489 µW | ≤ 500 µW |

**Layout checks:** DRC clean, antenna clean, LVS matches the full schematic
with its dummy devices.

![Step response before and after layout](docs/plots/step.png)

## Circuit

The OTA in Xschem, `sar_ota.sch`. XMD1 to XMD5 are the dummy transistors of the
layout.

![sar_ota.sch in Xschem](docs/plots/xschem_schematic.png)

Its symbol, `sar_ota.sym`:

<img src="docs/plots/xschem_symbol.png" alt="sar_ota.sym in Xschem" width="450">

Main testbench, `sar_ota_tb.sch`: error, step response, noise and power.

<img src="docs/plots/xschem_testbench.png" alt="sar_ota_tb.sch in Xschem" width="700">

Loop testbench, `sar_ota_tb_loop.sch`: loop gain and phase margin.

<img src="docs/plots/xschem_testbench_loop.png" alt="sar_ota_tb_loop.sch in Xschem" width="700">

## Documents

| Document | Content |
|---|---|
| [Project report](docs/SAR_Buffer_Project_Report.pdf) | the project step by step: specification, sizing, corners, resizing, layout, results |
| [Analog IC design concepts](docs/Analog_IC_Design_Concepts.pdf) | the ideas behind each step, from the transistor to the layout |
| [Final results](docs/SAR_Buffer_Final_Results.pdf) | all final numbers and plots |
| [Topology and compensation](docs/SAR_Buffer_Topology_and_Compensation.pdf) | why the circuit has this form |
| [gm/ID tables](docs/gmid.md) | how the transistor tables were made |

## Tools

| Tool | Version |
|---|---|
| Xschem | V3.4.8RC |
| ngspice | 45.2 |
| KLayout | 0.30.0 |
| Magic | 8.3.710 |
| PDK | gf180mcuD, volare `0fe599b2afb6708d281543108caf8310912f54af` |

The PDK is expected in `~/.volare`. The scripts need Python 3 with numpy,
matplotlib, klayout and docopt.

## How to open the files

Get the files with **Code > Download ZIP**, or with

```
git clone https://github.com/Kuldeep123836/sar-buffer-ota-gf180.git
```

- **Layout:** open `layout/sar_ota_full.gds` in KLayout. This works without the
  PDK. The PDK only adds the layer names and colours.
  If you see only empty boxes, choose Display > Full Hierarchy.
- **Schematic:** Xschem needs the PDK, because the transistor symbols are in it.
  Do step 1 below, then run `xschem sar_ota.sch` in the project folder.

## How to run it

All commands are run from the project folder, in the order shown here.

**1. Paths.** Some files contain absolute paths. The first command sets them to
your own folders. Xschem needs the second one in every new terminal.

```
sed -i "s#/home/vlsi/analog_designs/sar_buffer#$PWD#g; s#/home/vlsi#$HOME#g" *.sch gmid_*.spice xschemrc
export PDK_ROOT=~/.volare
```

**2. Simulation.** Start Xschem from the project folder, for example with
`xschem sar_ota_tb.sch`, then click Netlist and Simulate. The later steps use
the netlists, so do this once for all four testbenches.

| Testbench | What it measures |
|---|---|
| `sar_ota_tb.sch` | operating point, error, step response, noise, power |
| `sar_ota_tb_loop.sch` | loop gain and phase margin |
| `sar_ota_tb_psrr.sch` | supply rejection |
| `sar_ota_tb_cmrr.sch` | common-mode gain. CMRR is the DC gain minus this value |

**3. All 135 corners**

```
python3 run_corners.py
```

`python3 run_corners.py --typical` runs the typical case over the full signal.

**4. DRC and antenna check**

```
python3 ~/.volare/gf180mcuD/libs.tech/klayout/drc/run_drc.py --path=layout/sar_ota_full.gds --variant=D --topcell=sar_ota_full --run_dir=layout/drc
python3 ~/.volare/gf180mcuD/libs.tech/klayout/drc/run_drc.py --path=layout/sar_ota_full.gds --variant=D --topcell=sar_ota_full --run_dir=layout/drc/antenna --antenna_only
```

**5. LVS.** The first command takes the devices out of the simulation netlist
and writes them in the form the LVS deck reads.

```
{ echo ".SUBCKT sar_ota_full vdd vip vim out vss vb5 vb7"; sed -z 's/\n+ / /g' sim/sar_ota_tb.spice | grep -E "^X(MD?[1-9]|Cc|Rz) " | sed -E 's/^X//; s/ nf=.*( m=[0-9]+).*/\1/; s/ nf=.*//; s/[cr]_width/W/; s/[cr]_length/L/'; echo ".ENDS"; } > layout/sar_ota_full.cdl
python3 ~/.volare/gf180mcuD/libs.tech/klayout/lvs/run_lvs.py --layout=layout/sar_ota_full.gds --netlist=layout/sar_ota_full.cdl --variant=D --topcell=sar_ota_full --run_dir=layout/lvs --lvs_sub=vss
```

**6. Parasitic extraction** (capacitance only)

```
mkdir -p layout/pex; (cd layout/pex && PDK_ROOT=~/.volare magic -dnull -noconsole -rcfile ~/.volare/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc > magic.log 2>&1 << 'EOF'
gds read ../sar_ota_full.gds
load sar_ota_full
select top cell
flatten sar_ota_pex
load sar_ota_pex
select top cell
extract all
ext2spice lvs
ext2spice cthresh 0
ext2spice -o sar_ota_pex.spice
quit -noprompt
EOF
)
```

**7. Post-layout simulation.** This replaces the OTA in each testbench netlist
by the extracted layout and saves a copy that ends in `_layout`.

```
for t in sar_ota_tb sar_ota_tb_loop sar_ota_tb_psrr sar_ota_tb_cmrr; do
sed '/^\.subckt sar_ota /,/^\.ends/d; /^\.end$/d' sim/$t.spice > sim/${t}_layout.spice
cat >> sim/${t}_layout.spice << 'EOF'
.include ../layout/pex/sar_ota_pex.spice
.subckt sar_ota vdd vip vim out vss
Xpex vdd vb5 vim vip vss vb7 out sar_ota_pex
Ib5 vb5 vss 4.27u
Ib7 vb7 vss 8.2u
.ends
.end
EOF
done
```

Then, for example, `ngspice sim/sar_ota_tb_loop_layout.spice`.

**8. All 135 corners after layout.** The script runs on a copy of the two
netlists. The tail current is not read, because the extracted transistors have
other names.

```
D=layout/pex/corner_run; mkdir -p $D/sim
for t in sar_ota_tb sar_ota_tb_loop; do sed "s#^\.include \.\./layout/pex#.include $PWD/layout/pex#" sim/${t}_layout.spice > $D/sim/$t.spice; done
sed -e '/"i5_min_ua",/d' -e 's/^save all @m.*/save all/' -e 's/^let i5 = .*/let i5 = 0*v(out)/' run_corners.py > $D/run_corners.py
python3 $D/run_corners.py
```

**9. Random offset of 200 chips.** For the layout, use
`sim/sar_ota_tb_layout.spice` in the first line.

```
{ sed '/^\.control/,/^\.endc/d; /^\.end$/d; s/^\.temp.*/&\n.param sw_stat_mismatch=1/' sim/sar_ota_tb.spice
cat << 'EOF'
.control
setplot new
set mc = $curplot
let vos = vector(200)
let k = 0
setseed 1
repeat 200
reset
op
let err = (v(out)-v(net2))*1000
set val = $&err
destroy $curplot
setplot $mc
let vos[k] = $val
let k = k + 1
end
let average_mv = mean(vos)
let sigma_mv = stddev(vos)
print average_mv sigma_mv
.endc
.end
EOF
} > sim/run_mc.spice
ngspice -b sim/run_mc.spice 2>/dev/null | grep _mv
```

With 200 chips, sigma itself is uncertain by about 5 %, so another seed gives a
slightly different value.

## Files

| File or folder | Content |
|---|---|
| `sar_ota.sch`, `sar_ota.sym` | the OTA and its symbol |
| `sar_ota_tb*.sch` | the four testbenches |
| `run_corners.py`, `corners/` | the corner script and its results |
| `layout/sar_ota_full.gds` | the complete layout |
| `layout/block1.gds` to `block4.gds` | the four blocks. The top cell of block 1 is called `sar_ota` |
| `docs/` | documents and plots, and the raw output of the final runs in `docs/results` |
| `gmid*`, `run_char.sh`, `check.py`, `nmos_char.sch`, `sim/`, `tables/` | gm/ID characterisation |

## Limits

- The two bias currents are ideal sources.
- The extraction covers capacitance only, not wire resistance.
- There are no pads and no ESD protection. The layout is a block for use inside a chip.
