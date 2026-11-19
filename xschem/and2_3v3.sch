v {xschem version=3.4.5 file_version=1.2}
G {}
K {type=subcircuit
format="@name @pinlist @symname"
template="name=xand"
}
V {}
S {}
E {}
N -80 -40 -80 0 {lab=nand_out}
N 80 -40 80 0 {lab=y}
N -80 -100 -80 -80 {lab=vdda}
N 80 -100 80 -80 {lab=vdda}
N -80 40 -80 80 {lab=mid}
N -80 120 -80 160 {lab=vssa}
N 80 40 80 80 {lab=vssa}
N -80 0 40 0 {lab=nand_out}
C {ipin.sym} -140 -60 0 0 {name=p1 lab=a}
C {ipin.sym} -140 -20 0 0 {name=p2 lab=b}
C {iopin.sym} 140 0 0 0 {name=p3 lab=y}
C {iopin.sym} -80 -100 1 0 {name=p4 lab=vdda}
C {iopin.sym} 80 -100 1 0 {name=p5 lab=vdda}
C {iopin.sym} -80 160 3 0 {name=p6 lab=vssa}
C {iopin.sym} 80 80 3 0 {name=p7 lab=vssa}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -100 -60 0 0 {name=MP1
w=4.0u
l=0.5u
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
C {sky130_fd_pr/pfet_g5v0d10v5.sym} -60 -60 0 0 {name=MP2
w=4.0u
l=0.5u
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
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -80 20 0 0 {name=MN1
w=2.0u
l=0.5u
nf=1
mult=1
ad='int((nf+1)/2) * 2.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (2.0u/nf + 0.29u)'
as='int((nf+2)/2) * 2.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (2.0u/nf + 0.29u)'
nrd='0.29u / (2.0u/nf)' nrs='0.29u / (2.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} -80 100 0 0 {name=MN2
w=2.0u
l=0.5u
nf=1
mult=1
ad='int((nf+1)/2) * 2.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (2.0u/nf + 0.29u)'
as='int((nf+2)/2) * 2.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (2.0u/nf + 0.29u)'
nrd='0.29u / (2.0u/nf)' nrs='0.29u / (2.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__nfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 80 -60 0 0 {name=MP3
w=8.0u
l=0.5u
nf=2
mult=1
ad='int((nf+1)/2) * 8.0u/nf * 0.29u'
pd='2*int((nf+1)/2) * (8.0u/nf + 0.29u)'
as='int((nf+2)/2) * 8.0u/nf * 0.29u'
ps='2*int((nf+2)/2) * (8.0u/nf + 0.29u)'
nrd='0.29u / (8.0u/nf)' nrs='0.29u / (8.0u/nf)'
sa=0 sb=0 sd=0
model=sky130_fd_pr__pfet_g5v0d10v5
spiceprefix=X
}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 80 20 0 0 {name=MN3
w=4.0u
l=0.5u
nf=2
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
