v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N -110 -130 -30 -130 {lab=vh}
N -110 130 -30 130 {lab=vl}
N 150 -100 210 -100 {lab=#net1}
N 150 100 210 100 {lab=#net2}
N 50 -220 50 -160 {lab=vdd}
N 70 -210 70 -150 {lab=en}
N 50 10 50 40 {lab=vdd}
N 70 20 70 50 {lab=en}
N 50 160 50 190 {lab=vss}
N 70 150 70 180 {lab=ibias}
N 50 0 50 10 {lab=vdd}
N 50 190 50 200 {lab=vss}
N -60 -70 -60 70 {lab=vin}
N -60 -70 -30 -70 {lab=vin}
N -60 70 -30 70 {lab=vin}
N -130 0 -60 0 {lab=vin}
N -200 0 -130 -0 {lab=vin}
N 210 -100 210 -40 {lab=#net1}
N 210 40 210 100 {lab=#net2}
N 210 20 210 40 {lab=#net2}
N 210 20 250 20 {lab=#net2}
N 210 -40 210 -20 {lab=#net1}
N 210 -20 250 -20 {lab=#net1}
N 370 0 410 0 {lab=vout}
C {comparator/comparator.sym} 50 -100 0 0 {name=x1}
C {comparator/comparator.sym} 50 100 0 0 {name=x2}
C {lab_pin.sym} 50 -220 0 1 {name=p1 lab=vdd}
C {lab_pin.sym} 50 -40 0 1 {name=p2 lab=vss}
C {lab_pin.sym} 70 -210 0 1 {name=p3 lab=en}
C {lab_pin.sym} -110 -130 0 0 {name=p4 lab=vh}
C {lab_pin.sym} 70 -50 0 1 {name=p6 lab=ibias}
C {lab_pin.sym} 50 0 0 1 {name=p8 lab=vdd}
C {lab_pin.sym} 50 200 0 1 {name=p9 lab=vss}
C {lab_pin.sym} 70 20 0 1 {name=p10 lab=en}
C {lab_pin.sym} -110 130 0 0 {name=p12 lab=vl}
C {lab_pin.sym} 70 180 0 1 {name=p13 lab=ibias}
C {lab_pin.sym} 410 0 0 1 {name=p14 lab=vout}
C {lab_pin.sym} -200 0 0 0 {name=p5 lab=vin}
C {sky130_stdcells/and2_1.sym} 310 0 0 0 {name=x3 VGND=vss VNB=vss VPB=vdd VPWR=vdd prefix=sky130_fd_sc_hvl__}
C {iopin.sym} 340 -170 0 0 {name=p7 lab=vdd}
C {iopin.sym} 340 -190 0 0 {name=p11 lab=vss}
C {iopin.sym} 340 -310 0 0 {name=p15 lab=en}
C {iopin.sym} 340 -290 0 0 {name=p16 lab=vh}
C {iopin.sym} 340 -210 0 0 {name=p17 lab=ibias}
C {iopin.sym} 340 -250 0 0 {name=p18 lab=vl}
C {iopin.sym} 340 -230 0 0 {name=p19 lab=vout}
C {iopin.sym} 340 -270 0 0 {name=p20 lab=vin}
