v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 10 -20 10 -0 {lab=tail}
N 10 -20 210 -20 {lab=tail}
N 210 -20 210 -0 {lab=tail}
N 100 -60 100 -20 {lab=tail}
N 10 60 10 120 {lab=nd}
N 210 60 210 120 {lab=n1}
N 50 150 170 150 {lab=nd}
N 50 100 50 150 {lab=nd}
N 10 100 50 100 {lab=nd}
N 440 -60 440 40 {lab=out}
N 100 -150 100 -120 {lab=vdd}
N 100 -150 440 -150 {lab=vdd}
N 440 -150 440 -120 {lab=vdd}
N 520 -90 520 -60 {lab=vb7}
N 520 -60 560 -60 {lab=vb7}
N 560 -60 560 -40 {lab=vb7}
N -140 -150 -140 -120 {lab=vdd}
N -140 -150 100 -150 {lab=vdd}
N -100 -90 60 -90 {lab=vb5}
N -100 -90 -100 -60 {lab=vb5}
N -140 -60 -100 -60 {lab=vb5}
N 10 180 10 200 {lab=vss}
N 10 200 210 200 {lab=vss}
N 210 180 210 200 {lab=vss}
N 210 200 440 200 {lab=vss}
N 440 170 440 200 {lab=vss}
N 440 40 440 110 {lab=out}
N 210 80 270 80 {lab=n1}
N 330 80 350 80 {lab=nz}
N 410 80 440 80 {lab=out}
N 260 140 400 140 {lab=n1}
N 260 80 260 140 {lab=n1}
N 380 100 380 200 {lab=vss}
N -0 180 10 180 {lab=vss}
N -0 150 0 180 {lab=vss}
N 0 150 10 150 {lab=vss}
N 210 180 220 180 {lab=vss}
N 220 150 220 180 {lab=vss}
N 210 150 220 150 {lab=vss}
N 10 -0 20 -0 {lab=tail}
N 20 -0 20 30 {lab=tail}
N 10 30 20 30 {lab=tail}
N 200 0 210 0 {lab=tail}
N 200 0 200 30 {lab=tail}
N 200 30 210 30 {lab=tail}
N 100 -120 110 -120 {lab=vdd}
N 110 -120 110 -90 {lab=vdd}
N 100 -90 110 -90 {lab=vdd}
N -150 -120 -140 -120 {lab=vdd}
N -150 -120 -150 -90 {lab=vdd}
N -150 -90 -140 -90 {lab=vdd}
N 560 -120 570 -120 {lab=vdd}
N 570 -120 570 -90 {lab=vdd}
N 560 -90 570 -90 {lab=vdd}
N 430 -120 440 -120 {lab=vdd}
N 430 -120 430 -90 {lab=vdd}
N 430 -90 440 -90 {lab=vdd}
N 440 170 450 170 {lab=vss}
N 450 140 450 170 {lab=vss}
N 440 140 450 140 {lab=vss}
N -140 -0 -140 200 {lab=vss}
N -140 200 10 200 {lab=vss}
N 480 -90 520 -90 {lab=vb7}
N 560 -150 560 -120 {lab=vdd}
N 440 -150 560 -150 {lab=vdd}
N 560 20 560 200 {lab=vss}
N 440 200 560 200 {lab=vss}
C {symbols/pfet_03v3.sym} 80 -90 0 0 {name=M5
L=1u
W=33.8u
nf=2
m=10
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} -10 30 0 0 {name=M1
L=1u
W=64u
nf=8
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} 230 30 0 1 {name=M2
L=1u
W=64u
nf=8
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} 460 -90 0 1 {name=M7
L=1u
W=38.9u
nf=10
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} 540 -90 0 0 {name=M9
L=1u
W=3.89u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/nfet_03v3.sym} 30 150 0 1 {name=M3
L=2u
W=26u
nf=4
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
C {symbols/nfet_03v3.sym} 190 150 0 0 {name=M4
L=2u
W=26u
nf=4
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
C {symbols/nfet_03v3.sym} 420 140 0 0 {name=M6
L=0.5u
W=40.8u
nf=8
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
C {devices/isource.sym} -140 -30 0 0 {name=Ib5 value=4.27u}
C {devices/isource.sym} 560 -10 0 1 {name=Ib7 value=8.2u}
C {devices/lab_pin.sym} 100 -20 3 0 {name=p3 sig_type=std_logic lab=tail}
C {devices/lab_pin.sym} 10 80 0 0 {name=p4 sig_type=std_logic lab=nd}
C {devices/lab_pin.sym} 210 100 2 0 {name=p5 sig_type=std_logic lab=n1}
C {devices/lab_pin.sym} 340 80 3 0 {name=p6 sig_type=std_logic lab=nz}
C {devices/lab_pin.sym} -30 -90 3 0 {name=p7 sig_type=std_logic lab=vb5}
C {devices/lab_pin.sym} 500 -90 3 0 {name=p10 sig_type=std_logic lab=vb7}
C {symbols/cap_mim_2f0fF.sym} 300 80 3 1 {name=Cc
W=30.8u
L=30.8u
model=cap_mim_2f0_m4m5_noshield
spiceprefix=X
m=1}
C {symbols/ppolyf_u_1k.sym} 380 80 3 0 {name=Rz
W=2u
L=3u
model=ppolyf_u_1k
spiceprefix=X
m=1}
C {devices/iopin.sym} 190 -150 3 0 {name=p1 lab=vdd}
C {devices/iopin.sym} 150 200 1 0 {name=p12 lab=vss}
C {devices/iopin.sym} -30 30 2 0 {name=p2 lab=vim}
C {devices/iopin.sym} 250 30 0 0 {name=p13 lab=vip}
C {devices/opin.sym} 440 40 0 0 {name=p8 lab=out}
C {symbols/nfet_03v3.sym} -350 120 0 0 {name=MD1
L=2u
W=13u
nf=2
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
C {symbols/pfet_03v3.sym} -120 -90 0 1 {name=M8
L=1u
W=33.8u
nf=2
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} 70 320 0 0 {name=MD5
L=1u
W=3.89u
nf=1
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} -90 310 0 0 {name=MD4
L=1u
W=7.78u
nf=2
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} -260 300 0 0 {name=MD3
L=1u
W=37.69u
nf=3
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {symbols/pfet_03v3.sym} -490 260 0 0 {name=MD2
L=1u
W=16u
nf=2
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'" nrs="'0.18u / W'"
sa=0 sb=0 sd=0
model=pfet_03v3
spiceprefix=X
}
C {devices/lab_pin.sym} -330 90 1 0 {name=p9 sig_type=std_logic lab=nd}
C {devices/lab_pin.sym} -370 120 0 0 {name=p11 lab=vss}
C {devices/lab_pin.sym} -330 150 3 0 {name=p14 lab=vss}
C {devices/lab_pin.sym} -330 120 2 0 {name=p15 lab=vss}
C {devices/lab_pin.sym} -470 290 3 0 {name=p16 sig_type=std_logic lab=nd}
C {devices/lab_pin.sym} -510 260 0 0 {name=p17 sig_type=std_logic lab=tail}
C {devices/lab_pin.sym} -470 230 1 0 {name=p18 sig_type=std_logic lab=tail}
C {devices/lab_pin.sym} -470 260 2 0 {name=p19 sig_type=std_logic lab=tail}
C {devices/lab_pin.sym} -240 270 1 0 {name=p20 lab=vdd}
C {devices/lab_pin.sym} -240 300 2 0 {name=p21 lab=vdd}
C {devices/lab_pin.sym} -240 330 3 0 {name=p22 lab=vdd}
C {devices/lab_pin.sym} -280 300 0 0 {name=p23 lab=vdd}
C {devices/lab_pin.sym} -70 340 3 0 {name=p24 lab=out}
C {devices/lab_pin.sym} -70 280 1 0 {name=p25 lab=vdd}
C {devices/lab_pin.sym} -70 310 2 0 {name=p26 lab=vdd}
C {devices/lab_pin.sym} -110 310 0 0 {name=p27 lab=vdd}
C {devices/lab_pin.sym} 90 350 3 0 {name=p28 sig_type=std_logic lab=vb7}
C {devices/lab_pin.sym} 90 290 1 0 {name=p29 lab=vdd}
C {devices/lab_pin.sym} 90 320 2 0 {name=p30 lab=vdd}
C {devices/lab_pin.sym} 50 320 0 0 {name=p31 lab=vdd}
