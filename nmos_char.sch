v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -30 -40 80 -40 {lab=#net1}
N 80 -40 80 -30 {lab=#net1}
N 10 0 10 20 {lab=#net2}
N 10 0 40 0 {lab=#net2}
N -30 20 -30 80 {lab=0}
N -30 80 10 80 {lab=0}
N 10 80 80 80 {lab=0}
N 80 30 80 80 {lab=0}
N 80 0 80 30 {lab=0}
N 80 80 80 90 {lab=0}
C {symbols/nfet_03v3.sym} 60 0 0 0 {name=M1
L=0.5u
W=10u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=nfet_03v3
spiceprefix=X
}
C {devices/vsource.sym} -30 -10 0 0 {name=VDS value=1.65 savecurrent=false}
C {devices/vsource.sym} 10 50 0 0 {name=VGS value=0 savecurrent=false}
C {devices/gnd.sym} 80 90 0 0 {name=l1 lab=0}
C {devices/code_shown.sym} 170 -20 0 0 {name=s1 only_toplevel=true value="
.include /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/design.ngspice
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical
.control
set wr_singlescale
set wr_vecnames
save @m.xm1.m0[gm] @m.xm1.m0[id] @m.xm1.m0[gds] @m.xm1.m0[cgg]
dc VGS 0 3.3 0.01
let gm  = @m.xm1.m0[gm]
let id  = @m.xm1.m0[id]
let gds = @m.xm1.m0[gds]
let cgg = @m.xm1.m0[cgg]
wrdata nmos_L050.txt gm id gds cgg
.endc
"}
