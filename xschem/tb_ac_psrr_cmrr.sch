v {xschem version=3.4.5 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {TB: AC Small-Signal PSRR and CMRR Verification} -150 -180 0 0 0.3 0.3 {}
N -80 -40 -80 0 {lab=vin}
N 0 -40 0 0 {lab=vl}
N 80 -40 80 0 {lab=vh}
N 160 -40 160 0 {lab=vout}
C {wind_comp_3v3.sym} 40 40 0 0 {name=DUT}
C {devices/code_shown.sym} -300 -120 0 0 {name=SIM_COMMANDS
only_toplevel=true
format="tcleval( @value )"
value="
* Supplies and Bias with AC modulation
VDDA vdda 0 DC 3.3 AC 1.0
VSSA vssa 0 DC 0.0
VEN  en   0 DC 3.3
IBIAS vdda ibias DC 5u

* Operating point inside window: vin = 1.65V, vl = 1.1V, vh = 2.2V
VREF_L vl 0 DC 1.10
VREF_H vh 0 DC 2.20
VIN vin 0 DC 1.65 AC 0.0

.control
  save all
  * Frequency sweep from 1 Hz to 100 MHz
  ac dec 20 1 100MEG
  write ac_psrr.raw v(vout) v(vdda)

  * Calculate PSRR in dB: 20*log10(1 / v(vout))
  let psrr_db = 20 * log10(1 / (mag(v(vout)) + 1e-12))
  plot psrr_db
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
