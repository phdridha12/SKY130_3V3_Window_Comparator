v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=xota"
}
V {}
S {}
E {}
N -60 -40 -60 0 {lab=d1}
N 60 -40 60 0 {lab=out}
N -60 -100 -60 -80 {lab=vdda}
N 60 -100 60 -80 {lab=vdda}
N -60 -40 -20 -40 {}
N -20 -40 -20 0 {}
N -20 0 60 0 {lab=out}
N -60 40 -60 80 {}
N 60 40 60 80 {}
N -60 80 0 80 {lab=tail}
N 60 80 0 80 {lab=tail}
N 0 80 0 120 {lab=tail}
N 0 160 0 200 {lab=vssa}
C {iopin.sym} 60 0 0 0 {name=p1 lab=out}
C {iopin.sym} -60 -100 1 0 {name=p2 lab=vdda}
C {iopin.sym} 60 -100 1 0 {name=p3 lab=vdda}
C {iopin.sym} 0 200 3 0 {name=p4 lab=vssa}
C {ipin.sym} -120 20 0 0 {name=p5 lab=inp}
C {ipin.sym} 120 20 2 0 {name=p6 lab=inn}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -60 -60 0 0 {name=M3
w=12.0u
l=0.8u
nf=2
mult=1
ad='int((nf+1)/2) * 12.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (12.0u/nf + 0.29u)'
as='int((nf+2)/2) * 12.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (12.0u/nf + 0.29u)'
nrd='0.29u / (12.0u/nf)' nrs='0.29u / (12.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 60 -60 2 0 {name=M4
w=12.0u
l=0.8u
nf=2
mult=1
ad='int((nf+1)/2) * 12.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (12.0u/nf + 0.29u)'
as='int((nf+2)/2) * 12.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (12.0u/nf + 0.29u)'
nrd='0.29u / (12.0u/nf)' nrs='0.29u / (12.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -60 20 0 0 {name=M1
w=6.0u
l=0.8u
nf=2
mult=1
ad='int((nf+1)/2) * 6.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (6.0u/nf + 0.29u)'
as='int((nf+2)/2) * 6.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (6.0u/nf + 0.29u)'
nrd='0.29u / (6.0u/nf)' nrs='0.29u / (6.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 60 20 2 0 {name=M2
w=6.0u
l=0.8u
nf=2
mult=1
ad='int((nf+1)/2) * 6.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (6.0u/nf + 0.29u)'
as='int((nf+2)/2) * 6.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (6.0u/nf + 0.29u)'
nrd='0.29u / (6.0u/nf)' nrs='0.29u / (6.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 140 0 0 {name=M5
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
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
