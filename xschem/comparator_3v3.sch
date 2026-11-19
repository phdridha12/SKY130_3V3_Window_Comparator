v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=xcomp"
}
V {}
S {}
E {}
N -140 -20 -100 -20 {lab=inp}
N -140 20 -100 20 {lab=inn}
N 0 -60 0 -20 {lab=d1}
N 80 -60 80 -20 {lab=d2}
N 0 20 0 60 {lab=tail}
N 80 20 80 60 {lab=tail}
N 40 60 40 100 {lab=tail}
N 40 140 40 180 {lab=vssa}
N 140 -20 180 -20 {lab=d1}
N 140 20 180 20 {lab=d2}
N 240 0 280 0 {lab=ota_out}
N 320 0 360 0 {lab=out_b}
N 400 0 440 0 {lab=out}
C {ipin.sym} -140 -20 0 0 {name=p1 lab=inp}
C {ipin.sym} -140 20 0 0 {name=p2 lab=inn}
C {ipin.sym} -40 120 0 0 {name=p3 lab=ibias}
C {ipin.sym} -40 80 0 0 {name=p4 lab=en}
C {iopin.sym} 440 0 0 0 {name=p5 lab=out}
C {iopin.sym} 360 40 0 0 {name=p6 lab=out_b}
C {iopin.sym} 40 -120 1 0 {name=p7 lab=vdda}
C {iopin.sym} 40 180 3 0 {name=p8 lab=vssa}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 0 0 0 {name=M1
w=10.0u
l=1.0u
nf=2
mult=1
ad='int((nf+1)/2) * 10.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (10.0u/nf + 0.29u)'
as='int((nf+2)/2) * 10.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (10.0u/nf + 0.29u)'
nrd='0.29u / (10.0u/nf)' nrs='0.29u / (10.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 80 0 2 0 {name=M2
w=10.0u
l=1.0u
nf=2
mult=1
ad='int((nf+1)/2) * 10.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (10.0u/nf + 0.29u)'
as='int((nf+2)/2) * 10.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (10.0u/nf + 0.29u)'
nrd='0.29u / (10.0u/nf)' nrs='0.29u / (10.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 40 120 0 0 {name=M_TAIL
w=8.0u
l=1.0u
nf=2
mult=1
ad='int((nf+1)/2) * 8.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (8.0u/nf + 0.29u)'
as='int((nf+2)/2) * 8.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (8.0u/nf + 0.29u)'
nrd='0.29u / (8.0u/nf)' nrs='0.29u / (8.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {decision_circuit_3v3.sym} 40 -80 0 0 {name=xdec1}
C {final_stage_ota_3v3.sym} 210 0 0 0 {name=xota1}
C {inv_3v3.sym} 300 0 0 0 {name=xinv1}
C {inv_3v3.sym} 380 0 0 0 {name=xinv2}
