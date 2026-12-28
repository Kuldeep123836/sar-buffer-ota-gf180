v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 240 -80 240 -70 {lab=#net1}
N 150 -80 240 -80 {lab=#net1}
N 150 -60 220 -60 {lab=#net2}
N 220 -60 220 20 {lab=#net2}
N 150 -20 160 -20 {lab=out}
N 170 -20 170 50 {lab=out}
N 160 -20 170 -20 {lab=out}
N 170 -50 200 -50 {lab=#net3}
N 170 -50 170 -40 {lab=#net3}
N 150 -40 170 -40 {lab=#net3}
N 170 10 200 10 {lab=out}
N 210 -30 210 100 {lab=#net3}
N 170 -30 210 -30 {lab=#net3}
N 170 -40 170 -30 {lab=#net3}
C {sar_ota.sym} 0 -40 0 0 {name=x1}
C {devices/vsource.sym} 240 -40 0 0 {name=Vdd value=3.3 savecurrent=false}
C {devices/gnd.sym} 240 -10 0 0 {name=l1 lab=0}
C {devices/gnd.sym} 150 0 0 0 {name=l2 lab=0}
C {devices/vsource.sym} 220 50 0 0 {name=Vinp value="dc 1.65 ac 0" savecurrent=false}
C {devices/gnd.sym} 220 80 0 0 {name=l3 lab=0}
C {devices/capa.sym} 170 80 0 0 {name=CL
m=1
value=2p
footprint=1206
device="ceramic capacitor"}
C {devices/gnd.sym} 170 110 0 0 {name=l4 lab=0}
C {devices/code_shown.sym} -210 -350 0 0 {name=s1 only_toplevel=false value=".include /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/design.ngspice
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice mimcap_typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice res_typical
.temp 27
.control
ac dec 100 1 1G
let gain_db = vdb(out)
let phase = 180/pi*cph(out)
meas ac dc_gain find gain_db at=1
meas ac unity_gain_freq when gain_db=0
meas ac phase_margin find phase when gain_db=0
meas ac gain_at_0deg find gain_db when phase=0
plot gain_db phase xlog
.endc"}
C {devices/ind.sym} 200 -20 0 0 {name=L5
m=1
value=1G
footprint=1206
device=inductor}
C {devices/capa.sym} 210 130 0 0 {name=C1
m=1
value=1G
footprint=1206
device="ceramic capacitor"}
C {devices/vsource.sym} 210 190 0 0 {name=Vdd1 value="dc 0 ac 1" savecurrent=false}
C {devices/gnd.sym} 210 220 0 0 {name=l6 lab=0}
C {devices/lab_pin.sym} 150 -20 3 0 {name=p1 sig_type=std_logic lab=out}
