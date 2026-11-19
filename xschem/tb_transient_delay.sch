v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {TB: Transient Propagation Delay & Overdrive Analysis} -150 -180 0 0 0.3 0.3 {}
N -80 -40 -80 0 {lab=vin}
N 0 -40 0 0 {lab=vl}
N 80 -40 80 0 {lab=vh}
N 160 -40 160 0 {lab=vout}
C {wind_comp_3v3.sym} 40 40 0 0 {name=DUT}
C {devices/code_shown.sym} -300 -120 0 0 {name=SIM_COMMANDS
only_toplevel=true
format="tcleval( @value )"
value="
* Supplies and Bias
VDDA vdda 0 DC 3.3
VSSA vssa 0 DC 0.0
VEN  en   0 DC 3.3
IBIAS vdda ibias DC 5u

* Threshold references
VREF_L vl 0 DC 1.10
VREF_H vh 0 DC 2.20

* Input pulse traversing the window:
* Starts at 0.8V (below VL), steps to 1.65V (inside window), then steps to 2.5V (above VH)
VIN vin 0 PULSE(0.8 1.65 10n 100p 100p 50n 120n)

* Output capacitive loading: 1.0 pF
CLOAD vout 0 1.0p
CLOAD_B vout_b 0 1.0p

.control
  save all
  tran 10p 150n
  write tran_delay.raw v(vin) v(vout) v(vout_b) v(vl) v(vh)

  * Measure propagation delay t_pHL and t_pLH at 50% threshold (1.65V)
  meas tran t_pHL trig v(vin) val=1.10 rise=1 targ v(vout) val=1.65 fall=1
  meas tran t_pLH trig v(vin) val=2.20 rise=1 targ v(vout) val=1.65 rise=1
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
