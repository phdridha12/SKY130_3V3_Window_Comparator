v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
L 4 -880 -250 -860 -250 {}
L 4 -880 -250 -880 -210 {}
L 4 -880 -210 -860 -210 {}
L 4 -880 -230 -870 -230 {}
L 4 -850 -250 -850 -210 {}
L 4 -850 -250 -830 -210 {}
L 4 -830 -250 -830 -210 {}
L 4 -710 -250 -690 -250 {}
L 4 -710 -250 -710 -210 {}
L 4 -710 -210 -690 -210 {}
L 4 -710 -230 -700 -230 {}
L 4 -810 -240 -810 -210 {}
L 4 -810 -240 -800 -250 {}
L 4 -800 -250 -790 -250 {}
L 4 -790 -250 -780 -240 {}
L 4 -780 -240 -780 -210 {}
L 4 -810 -230 -780 -230 {}
L 4 -760 -250 -760 -210 {}
L 4 -760 -210 -750 -210 {}
L 4 -750 -210 -740 -210 {}
L 4 -740 -210 -730 -220 {}
L 4 -730 -230 -730 -220 {}
L 4 -740 -230 -730 -230 {}
L 4 -750 -230 -740 -230 {}
L 4 -750 -230 -730 -240 {}
L 4 -730 -250 -730 -240 {}
L 4 -760 -250 -730 -250 {}
L 4 -670 -250 -670 -210 {}
L 4 -670 -210 -650 -210 {}
L 4 -620 -210 -590 -210 {}
L 4 -540 -260 -540 -210 {}
L 4 -540 -230 -530 -240 {}
L 4 -530 -240 -520 -260 {}
L 4 -530 -240 -520 -210 {}
L 4 -500 -260 -480 -260 {}
L 4 -500 -260 -500 -210 {}
L 4 -500 -210 -480 -210 {}
L 4 -500 -230 -490 -230 {}
L 4 -460 -260 -440 -240 {}
L 4 -440 -240 -420 -260 {}
L 4 -440 -240 -440 -210 {}
L 4 -370 -260 -360 -250 {}
L 4 -390 -260 -370 -260 {}
L 4 -400 -250 -390 -260 {}
L 4 -400 -250 -390 -240 {}
L 4 -390 -240 -370 -240 {}
L 4 -370 -240 -360 -230 {}
L 4 -360 -230 -360 -220 {}
L 4 -370 -210 -360 -220 {}
L 4 -390 -210 -370 -210 {}
L 4 -400 -220 -390 -210 {}
L 4 -660 -190 -660 20 {}
L 4 -870 -190 -870 20 {}
L 4 -460 -190 -460 20 {}
L 4 -360 -190 -360 20 {}
L 4 -870 -190 -360 -190 {}
L 4 -870 20 -360 20 {}
N -610 40 -610 70 {lab=vdd}
N -740 70 -480 70 {lab=vdd}
N -740 70 -740 110 {lab=vdd}
N -740 110 -740 140 {lab=vdd}
N -480 70 -480 110 {lab=vdd}
N -480 110 -480 140 {lab=vdd}
N -700 140 -520 140 {lab=p_mrr}
N -740 170 -740 250 {lab=p_mrr}
N -740 190 -690 140 {lab=p_mrr}
N -480 170 -480 250 {lab=vout}
N -480 210 -260 210 {lab=vout}
N -900 280 -780 280 {lab=vop}
N -440 280 -260 280 {lab=vom}
N -740 280 -480 280 {lab=vss}
N -740 310 -740 340 {lab=#net1}
N -480 310 -480 340 {lab=#net1}
N -740 340 -480 340 {lab=#net1}
N -610 340 -610 370 {lab=#net1}
N -780 400 -650 400 {lab=ibias}
N -610 400 -610 430 {lab=vss}
N -610 430 -610 460 {lab=vss}
N -770 -80 -770 -50 {lab=vss}
N -580 -120 -580 -90 {lab=vdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -720 140 0 1 {name=M1
W=0.8
L=0.5
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -500 140 0 0 {name=M3
W=0.8
L=0.5
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -760 280 0 0 {name=M2
W=0.75
L=0.5
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -460 280 0 1 {name=M4
W=0.75
L=0.5
nf=1
mult=2
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -630 400 0 0 {name=M5
W=0.42
L=1.5
nf=1
mult=6
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_g5v0d10v5
spiceprefix=X
}
C {iopin.sym} -440 -150 0 0 {name=p1 lab=vdd}
C {iopin.sym} -440 -130 0 0 {name=p2 lab=vss}
C {iopin.sym} -440 -110 0 0 {name=p6 lab=vout}
C {iopin.sym} -440 -90 0 0 {name=p3 lab=en_n}
C {iopin.sym} -440 -70 0 0 {name=p4 lab=ibias}
C {iopin.sym} -440 -50 0 0 {name=p5 lab=vop}
C {iopin.sym} -440 -30 0 0 {name=p37 lab=vom}
C {iopin.sym} -440 -10 0 0 {name=p38 lab=en}
C {lab_pin.sym} -610 40 0 1 {name=p7 lab=vdd}
C {lab_pin.sym} -610 140 1 0 {name=p17 lab=p_mrr}
C {lab_pin.sym} -610 280 1 0 {name=p39 lab=vss}
C {lab_pin.sym} -610 460 0 0 {name=p13 lab=vss}
C {lab_pin.sym} -900 280 0 0 {name=p15 lab=vop}
C {lab_pin.sym} -260 280 0 1 {name=p14 lab=vom}
C {lab_pin.sym} -260 210 0 1 {name=p16 lab=vout}
C {lab_pin.sym} -780 400 0 0 {name=p19 lab=ibias}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -790 -80 0 0 {name=M8
W=0.5
L=0.5
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=nfet_g5v0d10v5
spiceprefix=X
}
C {lab_pin.sym} -810 -80 2 1 {name=p21 lab=en_n}
C {lab_pin.sym} -770 -50 3 0 {name=p28 lab=vss}
C {lab_pin.sym} -770 -110 1 0 {name=p29 lab=vout}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -600 -90 0 0 {name=M9
W=0.5
L=0.5
nf=1
mult=1
ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')"
pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')"
as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')"
ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')"
nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')"
sa=0 sb=0 sd=0
model=pfet_g5v0d10v5
spiceprefix=X
}
C {lab_pin.sym} -620 -90 0 0 {name=p30 lab=en}
C {lab_pin.sym} -580 -120 1 0 {name=p31 lab=vdd}
C {lab_pin.sym} -580 -60 3 0 {name=p32 lab=p_mrr}
