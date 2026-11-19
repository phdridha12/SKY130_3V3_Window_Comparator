v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=xinv"
}
V {}
S {}
E {}
N 0 -40 0 0 {lab=y}
N 0 -100 0 -80 {lab=vdda}
N 0 40 0 80 {lab=vssa}
C {ipin.sym} -60 -20 0 0 {name=p1 lab=a}
C {iopin.sym} 60 0 0 0 {name=p2 lab=y}
C {iopin.sym} 0 -100 1 0 {name=p3 lab=vdda}
C {iopin.sym} 0 80 3 0 {name=p4 lab=vssa}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 -60 0 0 {name=MP1
w=6.0u
l=0.5u
nf=2
mult=1
ad='int((nf+1)/2) * 6.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (6.0u/nf + 0.29u)'
as='int((nf+2)/2) * 6.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (6.0u/nf + 0.29u)'
nrd='0.29u / (6.0u/nf)' nrs='0.29u / (6.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 20 0 0 {name=MN1
w=3.0u
l=0.5u
nf=2
mult=1
ad='int((nf+1)/2) * 3.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (3.0u/nf + 0.29u)'
as='int((nf+2)/2) * 3.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (3.0u/nf + 0.29u)'
nrd='0.29u / (3.0u/nf)' nrs='0.29u / (3.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
