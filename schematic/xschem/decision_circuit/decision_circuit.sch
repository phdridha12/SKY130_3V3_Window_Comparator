v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
L 4 -260 -770 -260 -680 {}
L 4 -260 -680 -230 -680 {}
L 4 -230 -680 -220 -690 {}
L 4 -220 -760 -220 -690 {}
L 4 -230 -770 -220 -760 {}
L 4 -260 -770 -230 -770 {}
L 4 -180 -770 -180 -690 {}
L 4 -180 -690 -170 -680 {}
L 4 -170 -680 -140 -680 {}
L 4 -140 -680 -130 -690 {}
L 4 -130 -770 -130 -690 {}
L 4 -100 -770 -100 -680 {}
L 4 -100 -770 -70 -740 {}
L 4 -70 -740 -50 -770 {}
L 4 -50 -770 -50 -680 {}
L 4 -30 -770 -30 -680 {}
L 4 -30 -770 0 -740 {}
L 4 0 -740 20 -770 {}
L 4 20 -770 20 -680 {}
L 4 50 -770 70 -770 {}
L 4 50 -680 70 -680 {}
L 4 60 -770 60 -680 {}
L 4 90 -770 140 -770 {}
L 4 90 -770 90 -680 {}
L 4 90 -680 140 -680 {}
L 4 90 -720 120 -720 {}
L 4 160 -760 170 -770 {}
L 4 160 -760 160 -740 {}
L 4 160 -740 170 -730 {}
L 4 170 -730 200 -730 {}
L 4 200 -730 210 -720 {}
L 4 210 -720 210 -700 {}
L 4 210 -700 210 -690 {}
L 4 200 -680 210 -690 {}
L 4 170 -680 200 -680 {}
L 4 160 -690 170 -680 {}
L 4 160 -700 160 -690 {}
L 4 170 -770 200 -770 {}
L 4 200 -770 210 -760 {}
L 4 210 -760 210 -750 {}
L 4 -300 -640 -300 -450 {}
L 4 -300 -450 280 -450 {}
L 4 280 -640 280 -450 {}
L 4 -300 -640 280 -640 {}
L 4 0 -640 0 -450 {}
L 4 280 -640 420 -640 {}
L 4 420 -640 420 -450 {}
L 4 280 -450 420 -450 {}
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
N 90 -560 130 -590 {lab=vss
spice_ignore=true}
N 130 -590 130 -560 {lab=vss
spice_ignore=true}
N 130 -560 200 -560 {lab=vss
spice_ignore=true}
N 130 -530 130 -500 {lab=vout
spice_ignore=true}
N -120 -590 -80 -560 {lab=vdd
spice_ignore=true}
N -120 -590 -120 -560 {lab=vdd
spice_ignore=true}
N -230 -560 -120 -560 {lab=vdd
spice_ignore=true}
N -120 -530 -120 -500 {lab=vout
spice_ignore=true}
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
C {iopin.sym} 320 -570 0 0 {name=p1 lab=vdd}
C {iopin.sym} 320 -550 0 0 {name=p2 lab=vss}
C {iopin.sym} 320 -530 0 0 {name=p3 lab=vota}
C {iopin.sym} 320 -510 0 0 {name=p4 lab=vota_n}
C {iopin.sym} 320 -490 0 0 {name=p5 lab=vout}
C {lab_pin.sym} 0 -310 0 0 {name=p6 lab=vdd}
C {lab_pin.sym} 0 0 3 0 {name=p7 lab=vss}
C {lab_pin.sym} -140 -190 0 0 {name=p8 lab=vota}
C {lab_pin.sym} 260 -50 0 1 {name=p9 lab=vota_n}
C {lab_pin.sym} 260 -140 0 1 {name=p10 lab=vout}
C {lab_pin.sym} 130 -500 0 0 {name=p11 sig_type=std_logic lab=vout
spice_ignore=true}
C {lab_pin.sym} 200 -560 0 1 {name=p12 sig_type=std_logic lab=vss
spice_ignore=true}
C {lab_pin.sym} -120 -500 0 0 {name=p13 sig_type=std_logic lab=vout
spice_ignore=true}
C {lab_pin.sym} -230 -560 0 0 {name=p14 sig_type=std_logic lab=vdd
spice_ignore=true}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -100 -560 0 1 {name=M4
W=1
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
spice_ignore=true}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 110 -560 0 0 {name=M5
W=1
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
spice_ignore=true}
