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
N 150 -40 170 -40 {lab=out}
N 170 -40 170 -20 {lab=out}
C {sar_ota.sym} 0 -40 0 0 {name=x1}
C {devices/vsource.sym} 240 -40 0 0 {name=Vdd value="3.3 ac 1" savecurrent=false}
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
C {devices/code_shown.sym} -230 -500 0 0 {name=s1 only_toplevel=false value=".include /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/design.ngspice
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice mimcap_typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice res_typical
.temp 27
.control
ac dec 20 1 1G
let psrr = -vdb(out)
meas ac psrr_dc find psrr at=1
meas ac psrr_1meg find psrr at=1meg
meas ac psrr_10meg find psrr at=10meg
plot psrr
.endc"}
C {devices/lab_pin.sym} 160 -20 3 0 {name=p1 sig_type=std_logic lab=out}
