v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {TB: PVT Corners and Monte Carlo Statistical Verification} -150 -180 0 0 0.3 0.3 {}
N -80 -40 -80 0 {lab=vin}
N 0 -40 0 0 {lab=vl}
N 80 -40 80 0 {lab=vh}
N 160 -40 160 0 {lab=vout}
C {wind_comp_3v3.sym} 40 40 0 0 {name=DUT}
C {devices/code_shown.sym} -300 -120 0 0 {name=SIM_COMMANDS
only_toplevel=true
format="tcleval( @value )"
value="
* Parameterized PVT & Monte Carlo harness
.param vsupply=3.3
.param temp_op=27

VDDA vdda 0 DC {vsupply}
VSSA vssa 0 DC 0.0
VEN  en   0 DC {vsupply}
IBIAS vdda ibias DC 5u

VREF_L vl 0 DC 1.10
VREF_H vh 0 DC 2.20
VIN vin 0 DC 1.65

.control
  save all
  * Statistical mismatch loop placeholder (executed via Python wrapper)
  op
  write pvt_dc_op.raw
.endc
"
place=header}
C {devices/code_shown.sym} -300 120 0 0 {name=MODELS
only_toplevel=true
format="tcleval( @value )"
value="
.lib \\"$::PDK_ROOT/sky130A/libs.tech/ngspice/sky130.lib.spice\\" tt
"
place=header}
