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
C {devices/vsource.sym} 240 -40 0 0 {name=Vdd value=3.3 savecurrent=false}
C {devices/gnd.sym} 240 -10 0 0 {name=l1 lab=0}
C {devices/gnd.sym} 150 0 0 0 {name=l2 lab=0}
C {devices/vsource.sym} 220 50 0 0 {name=Vinp value="dc 1.65 ac 1 pulse(0.2 2.2 50n 1n 1n 1u 4u)" savecurrent=false}
C {devices/gnd.sym} 220 80 0 0 {name=l3 lab=0}
C {devices/capa.sym} 170 80 0 0 {name=CL
m=1
value=2p
footprint=1206
device="ceramic capacitor"}
C {devices/gnd.sym} 170 110 0 0 {name=l4 lab=0}
C {devices/code_shown.sym} -230 -740 0 0 {name=s1 only_toplevel=false value=".include /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/design.ngspice
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice mimcap_typical
.lib /home/vlsi/.volare/gf180mcuD/libs.tech/ngspice/sm141064.ngspice res_typical
.temp 27
.options reltol=1e-5
.control
dc Vinp 0.2 2.2 0.05
let err_mv = (v(out)-v(net2))*1000
let power_uw = -i(Vdd)*3.3e6
meas dc err_max max err_mv
meas dc err_min min err_mv
let error_change_lsb = (err_max-err_min)/0.48828
print error_change_lsb
meas dc power_max_uw max power_uw
tran 0.5n 2.05u
meas tran v_high find v(out) at=1.04u
meas tran v_low find v(out) at=2.04u
let off_high = abs(v(out)-v_high)
let off_low = abs(v(out)-v_low)
meas tran t_up when off_high=244u fall=last to=1.04u
meas tran t_down when off_low=244u fall=last
let settle_rise_ns = (t_up-50n)*1e9
let settle_fall_ns = (t_down-1051n)*1e9
meas tran t_ramp trig v(out) val=0.6 rise=1 targ v(out) val=1.8 rise=1
let slew_rise = 1.2/t_ramp*1e-6
print settle_rise_ns settle_fall_ns slew_rise
plot v(out) v(net2)
noise v(out) Vinp dec 20 1 1G
let noise_uv = onoise_total*1e6
print noise_uv
.endc"}
C {devices/lab_pin.sym} 160 -20 3 0 {name=p1 sig_type=std_logic lab=out}
