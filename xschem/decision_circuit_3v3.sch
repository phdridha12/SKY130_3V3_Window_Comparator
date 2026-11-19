v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=xdec"
}
V {}
S {}
E {}
N -80 -40 -80 0 {lab=outp}
N 80 -40 80 0 {lab=outn}
N -80 -100 -80 -80 {lab=vdda}
N 80 -100 80 -80 {lab=vdda}
N -150 0 -80 0 {lab=outp}
N 80 0 150 0 {lab=outn}
N -80 0 -40 0 {lab=outp}
N 40 0 80 0 {lab=outn}
N -40 0 -40 40 {}
N 40 0 40 40 {}
N -40 40 60 40 {}
N 40 40 -60 40 {}
C {iopin.sym} -150 0 0 0 {name=p1 lab=outp}
C {iopin.sym} 150 0 2 0 {name=p2 lab=outn}
C {iopin.sym} -80 -100 1 0 {name=p3 lab=vdda}
C {iopin.sym} 80 -100 1 0 {name=p4 lab=vdda}
C {ipin.sym} -80 80 1 0 {name=p5 lab=inp}
C {ipin.sym} 80 80 1 0 {name=p6 lab=inn}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -80 -60 0 0 {name=M1
w=4.0u
l=1.0u
nf=1
mult=1
ad='int((nf+1)/2) * 4.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (4.0u/nf + 0.29u)'
as='int((nf+2)/2) * 4.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (4.0u/nf + 0.29u)'
nrd='0.29u / (4.0u/nf)' nrs='0.29u / (4.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 80 -60 2 0 {name=M2
w=4.0u
l=1.0u
nf=1
mult=1
ad='int((nf+1)/2) * 4.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (4.0u/nf + 0.29u)'
as='int((nf+2)/2) * 4.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (4.0u/nf + 0.29u)'
nrd='0.29u / (4.0u/nf)' nrs='0.29u / (4.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -40 -10 0 0 {name=M3
w=3.0u
l=1.0u
nf=1
mult=1
ad='int((nf+1)/2) * 3.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (3.0u/nf + 0.29u)'
as='int((nf+2)/2) * 3.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (3.0u/nf + 0.29u)'
nrd='0.29u / (3.0u/nf)' nrs='0.29u / (3.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 40 -10 2 0 {name=M4
w=3.0u
l=1.0u
nf=1
mult=1
ad='int((nf+1)/2) * 3.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (3.0u/nf + 0.29u)'
as='int((nf+2)/2) * 3.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (3.0u/nf + 0.29u)'
nrd='0.29u / (3.0u/nf)' nrs='0.29u / (3.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
