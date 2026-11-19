v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {TB: DC Transfer and Hysteresis Simulation (wind_comp_3v3)} -150 -180 0 0 0.3 0.3 {}
N -80 -40 -80 0 {lab=vin}
N 0 -40 0 0 {lab=vl}
N 80 -40 80 0 {lab=vh}
N 160 -40 160 0 {lab=vout}
C {wind_comp_3v3.sym} 40 40 0 0 {name=DUT}
C {devices/code_shown.sym} -300 -120 0 0 {name=SIM_COMMANDS
only_toplevel=true
format="tcleval( @value )"
value="
* Supply voltages
VDDA vdda 0 DC 3.3
VSSA vssa 0 DC 0.0
VEN  en   0 DC 3.3
IBIAS vdda ibias DC 5u

* Reference thresholds
VREF_L vl 0 DC 1.10
VREF_H vh 0 DC 2.20

* Input DC ramp for hysteresis analysis
VIN vin 0 DC 0.5

.control
  save all
  * Forward sweep: 0.5V -> 2.8V
  dc VIN 0.5 2.8 0.001
  setplot dc1
  write dc_hysteresis_fwd.raw v(vin) v(vout) v(vout_b) v(vl) v(vh)

  * Reverse sweep: 2.8V -> 0.5V
  dc VIN 2.8 0.5 -0.001
  setplot dc2
  write dc_hysteresis_rev.raw v(vin) v(vout) v(vout_b) v(vl) v(vh)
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
