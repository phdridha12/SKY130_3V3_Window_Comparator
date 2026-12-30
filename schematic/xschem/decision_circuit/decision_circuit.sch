v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
L 4 -300 -660 -300 -570 {}
L 4 -300 -570 -270 -570 {}
L 4 -270 -570 -260 -580 {}
L 4 -260 -650 -260 -580 {}
L 4 -270 -660 -260 -650 {}
L 4 -300 -660 -270 -660 {}
L 4 -220 -660 -220 -580 {}
L 4 -220 -580 -210 -570 {}
L 4 -210 -570 -180 -570 {}
L 4 -180 -570 -170 -580 {}
L 4 -170 -660 -170 -580 {}
L 4 -140 -660 -140 -570 {}
L 4 -140 -660 -110 -630 {}
L 4 -110 -630 -90 -660 {}
L 4 -90 -660 -90 -570 {}
L 4 -70 -660 -70 -570 {}
L 4 -70 -660 -40 -630 {}
L 4 -40 -630 -20 -660 {}
L 4 -20 -660 -20 -570 {}
L 4 10 -660 30 -660 {}
L 4 10 -570 30 -570 {}
L 4 20 -660 20 -570 {}
L 4 50 -660 100 -660 {}
L 4 50 -660 50 -570 {}
L 4 50 -570 100 -570 {}
L 4 50 -610 80 -610 {}
L 4 120 -650 130 -660 {}
L 4 120 -650 120 -630 {}
L 4 120 -630 130 -620 {}
L 4 130 -620 160 -620 {}
L 4 160 -620 170 -610 {}
L 4 170 -610 170 -590 {}
L 4 170 -590 170 -580 {}
L 4 160 -570 170 -580 {}
L 4 130 -570 160 -570 {}
L 4 120 -580 130 -570 {}
L 4 120 -590 120 -580 {}
L 4 130 -660 160 -660 {}
L 4 160 -660 170 -650 {}
L 4 170 -650 170 -640 {}
L 4 -340 -530 -340 -340 {}
L 4 -340 -340 240 -340 {}
L 4 240 -530 240 -340 {}
L 4 -340 -530 240 -530 {}
L 4 240 -530 380 -530 {}
L 4 380 -530 380 -340 {}
L 4 240 -340 380 -340 {}
N -140 -100 -140 -80 {lab=vout}
N -140 -100 150 -100 {lab=vout}
N 150 -100 150 -80 {lab=vout}
N -0 -160 0 -100 {lab=vout}
N -190 -50 -180 -50 {lab=vout}
N -190 -100 -190 -50 {lab=vout}
N -190 -100 -140 -100 {lab=vout}
N -140 -50 150 -50 {lab=vss}
N -140 -20 -140 -0 {lab=vss}
N -140 -0 150 -0 {lab=vss}
N 150 -20 150 -0 {lab=vss}
N 0 -140 260 -140 {lab=vout}
N -140 -190 -40 -190 {lab=vota}
N 0 -310 0 -220 {lab=vdd}
N 190 -50 260 -50 {lab=vota_n}
N 0 -50 0 0 {lab=vss}
N 0 -220 -0 -190 {lab=vdd}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -20 -190 0 0 {name=M1
W=2.4
L=2.2
nf=2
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
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -160 -50 0 0 {name=M2
W=0.65
L=0.75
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
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 170 -50 0 1 {name=M3
W=0.58
L=0.75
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
C {iopin.sym} 190 -280 0 0 {name=p1 lab=vdd}
C {iopin.sym} 190 -260 0 0 {name=p2 lab=vss}
C {iopin.sym} 190 -240 0 0 {name=p3 lab=vota}
C {iopin.sym} 190 -220 0 0 {name=p4 lab=vota_n}
C {iopin.sym} 190 -200 0 0 {name=p5 lab=vout}
C {lab_pin.sym} 0 -310 0 0 {name=p6 lab=vdd}
C {lab_pin.sym} 0 0 3 0 {name=p7 lab=vss}
C {lab_pin.sym} -140 -190 0 0 {name=p8 lab=vota}
C {lab_pin.sym} 260 -50 0 1 {name=p9 lab=vota_n}
C {lab_pin.sym} 260 -140 0 1 {name=p10 lab=vout}
