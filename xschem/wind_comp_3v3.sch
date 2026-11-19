v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=x1"
}
V {}
S {}
E {}
N -100 -80 -60 -80 {lab=vin}
N -100 -40 -60 -40 {lab=vh}
N -100 40 -60 40 {lab=vl}
N -100 80 -60 80 {lab=vin}
N 60 -60 120 -60 {lab=c_high}
N 60 60 120 60 {lab=c_low}
N 120 -60 160 -20 {}
N 120 60 160 20 {}
N 200 0 240 0 {lab=vout}
N 240 0 280 0 {lab=vout}
N 320 0 360 0 {lab=vout_b}
N 0 -120 0 -100 {lab=vdda}
N 0 100 0 120 {lab=vssa}
N -40 -20 -40 20 {lab=en}
N -20 -20 -20 20 {lab=ibias}
C {ipin.sym} -140 -80 0 0 {name=p1 lab=vin}
C {ipin.sym} -140 -40 0 0 {name=p2 lab=vh}
C {ipin.sym} -140 40 0 0 {name=p3 lab=vl}
C {ipin.sym} -140 120 0 0 {name=p4 lab=en}
C {ipin.sym} -140 160 0 0 {name=p5 lab=ibias}
C {iopin.sym} 240 40 0 0 {name=p6 lab=vout}
C {iopin.sym} 360 0 0 0 {name=p7 lab=vout_b}
C {iopin.sym} 0 -140 1 0 {name=p8 lab=vdda}
C {iopin.sym} 0 140 3 0 {name=p9 lab=vssa}
C {comparator_3v3.sym} 0 -60 0 0 {name=xcomp_high}
C {comparator_3v3.sym} 0 60 0 0 {name=xcomp_low}
C {and2_3v3.sym} 180 0 0 0 {name=xand1}
C {inv_3v3.sym} 300 0 0 0 {name=xinv1}
C {devices/code_shown.sym} -300 -140 0 0 {name=SKY130_MODELS
only_toplevel=true
format="tcleval( @value )"
value="
.lib \\"$::PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice\\" tt
"
place=header}
