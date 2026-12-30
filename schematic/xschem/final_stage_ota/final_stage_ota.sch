v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
L 4 -830 -330 -810 -330 {}
L 4 -830 -330 -830 -290 {}
L 4 -830 -290 -810 -290 {}
L 4 -830 -310 -820 -310 {}
L 4 -800 -330 -800 -290 {}
L 4 -800 -330 -780 -290 {}
L 4 -780 -330 -780 -290 {}
L 4 -660 -330 -640 -330 {}
L 4 -660 -330 -660 -290 {}
L 4 -660 -290 -640 -290 {}
L 4 -660 -310 -650 -310 {}
L 4 -760 -320 -760 -290 {}
L 4 -760 -320 -750 -330 {}
L 4 -750 -330 -740 -330 {}
L 4 -740 -330 -730 -320 {}
L 4 -730 -320 -730 -290 {}
L 4 -760 -310 -730 -310 {}
L 4 -710 -330 -710 -290 {}
L 4 -710 -290 -700 -290 {}
L 4 -700 -290 -690 -290 {}
L 4 -690 -290 -680 -300 {}
L 4 -680 -310 -680 -300 {}
L 4 -690 -310 -680 -310 {}
L 4 -700 -310 -690 -310 {}
L 4 -700 -310 -680 -320 {}
L 4 -680 -330 -680 -320 {}
L 4 -710 -330 -680 -330 {}
L 4 -620 -330 -620 -290 {}
L 4 -620 -290 -600 -290 {}
L 4 -570 -290 -540 -290 {}
L 4 -490 -340 -490 -290 {}
L 4 -490 -310 -480 -320 {}
L 4 -480 -320 -470 -340 {}
L 4 -480 -320 -470 -290 {}
L 4 -450 -340 -430 -340 {}
L 4 -450 -340 -450 -290 {}
L 4 -450 -290 -430 -290 {}
L 4 -450 -310 -440 -310 {}
L 4 -410 -340 -390 -320 {}
L 4 -390 -320 -370 -340 {}
L 4 -390 -320 -390 -290 {}
L 4 -320 -340 -310 -330 {}
L 4 -340 -340 -320 -340 {}
L 4 -350 -330 -340 -340 {}
L 4 -350 -330 -340 -320 {}
L 4 -340 -320 -320 -320 {}
L 4 -320 -320 -310 -310 {}
L 4 -310 -310 -310 -300 {}
L 4 -320 -290 -310 -300 {}
L 4 -340 -290 -320 -290 {}
L 4 -350 -300 -340 -290 {}
L 4 -610 -270 -610 -60 {}
L 4 -820 -270 -820 -60 {}
L 4 -410 -270 -410 -60 {}
L 4 -310 -270 -310 -60 {}
L 4 -820 -270 -310 -270 {}
L 4 -820 -60 -310 -60 {}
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
N -720 -160 -720 -130 {lab=vss}
N -530 -200 -530 -170 {lab=vdd}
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
C {iopin.sym} -390 -230 0 0 {name=p1 lab=vdd}
C {iopin.sym} -390 -210 0 0 {name=p2 lab=vss}
C {iopin.sym} -390 -190 0 0 {name=p6 lab=vout}
C {iopin.sym} -390 -170 0 0 {name=p3 lab=en_n}
C {iopin.sym} -390 -150 0 0 {name=p4 lab=ibias}
C {iopin.sym} -390 -130 0 0 {name=p5 lab=vop}
C {iopin.sym} -390 -110 0 0 {name=p37 lab=vom}
C {iopin.sym} -390 -90 0 0 {name=p38 lab=en}
C {lab_pin.sym} -610 40 0 1 {name=p7 lab=vdd}
C {lab_pin.sym} -610 140 1 0 {name=p17 lab=p_mrr}
C {lab_pin.sym} -610 280 1 0 {name=p39 lab=vss}
C {lab_pin.sym} -610 460 0 0 {name=p13 lab=vss}
C {lab_pin.sym} -900 280 0 0 {name=p15 lab=vop}
C {lab_pin.sym} -260 280 0 1 {name=p14 lab=vom}
C {lab_pin.sym} -260 210 0 1 {name=p16 lab=vout}
C {lab_pin.sym} -780 400 0 0 {name=p19 lab=ibias}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -740 -160 0 0 {name=M8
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
C {lab_pin.sym} -760 -160 2 1 {name=p21 lab=en_n}
C {lab_pin.sym} -720 -130 3 0 {name=p28 lab=vss}
C {lab_pin.sym} -720 -190 1 0 {name=p29 lab=vout}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -550 -170 0 0 {name=M9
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
C {lab_pin.sym} -570 -170 0 0 {name=p30 lab=en}
C {lab_pin.sym} -530 -200 1 0 {name=p31 lab=vdd}
C {lab_pin.sym} -530 -140 3 0 {name=p32 lab=p_mrr}
