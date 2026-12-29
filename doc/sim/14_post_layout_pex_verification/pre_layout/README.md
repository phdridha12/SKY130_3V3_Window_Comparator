# 14_post_layout_pex_verification

**Post-Layout PEX Full Re-Simulation**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Pre-Layout Schematic (`wind_comp_3v3_tb`) |
| **Suite** | Proposal |
| **PDK Corner / Conditions** | `sky130A` · `tt` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PENDING` |

## 1. Measured Results Metrics

> **Zero Fabrication Policy:** Measured values remain `TBD` until manual schematic capture / layout extraction is completed and executed in `ngspice`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `tplh_pex / tphl_pex` | <= 25 (Typ 12) | TBD | ns | PENDING |
| `tr_pex / tf_pex` | <= 4.0 (Typ 2.0) | TBD | ns | PENDING |
| `vth_l_pex / vth_h_pex` | 1.10 / 2.20 | TBD | V | PENDING |
| `pstat_pex` | <= 90 (Typ 45) | TBD | uW | PENDING |

## 2. Engineering Notes

*Pending ngspice execution. Paste verified ngspice log summary and measurement outputs here once simulated.*

## 3. Principal Code (`principal.spice`)

```spice
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Nominal 1.2 V POR / Brown-Out / Over-Voltage Window: VL = 1.00 V, VH = 1.40 V (vcm=1.20 V, vrise=0.20 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.2 vrise=0.2
.param vh={vcm+vrise} vl={vcm-vrise}
.param ibias=2u en=3.3 cload=0.1p rload=1G
.param fin=10k vamp=1.65 tnom=27
.param ac_vdd=0 ac_vss=0
.temp {tnom}
.option method=gear
.option savecurrents
.option filetype=ascii
.option color0=white
.option color1=black
.option hcopydevtype=svg
Vdd vdd 0 dc {vdd} ac {ac_vdd}
Vvh vh 0 dc {vh}
Cload vout 0 {cload}
Rload vout vss {rload}
Vvl vl 0 dc {vl} ac 0
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
```

## 4. Active Code (`active.spice`)

```spice
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 1n 5u
meas tran tplh_pex TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tphl_pex TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
meas tran tr_pex TRIG v(vout) VAL=0.33 RISE=1 TARG v(vout) VAL=2.97 RISE=1
meas tran tf_pex TRIG v(vout) VAL=2.97 FALL=1 TARG v(vout) VAL=0.33 FALL=1
set p_tr = $curplot
dc Vin 0 3.3 2m
meas dc vth_l_pex WHEN v(vout)=1.65 RISE=1
meas dc vth_h_pex WHEN v(vout)=1.65 FALL=1
let pstat_vec = -i(Vdd) * v(vdd)
meas dc pstat_pex FIND pstat_vec AT=1.20
set p_dc = $curplot
setplot $p_tr
print {$p_dc}.pstat_pex {$p_dc}.vth_l_pex {$p_dc}.vth_h_pex tplh_pex tphl_pex tr_pex tf_pex
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "14_post_layout_pex_verification"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "14_post_layout_pex_verification"
.endc
```

## 5. Xschem `code_shown.sym` Snippets (`xschem_code_shown.txt`)

```text
C {devices/code_shown.sym} -220 -160 0 0 {name=PRINCIPAL_BLOCK
only_toplevel=true
format="tcleval( @value )"
value="
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Nominal 1.2 V POR / Brown-Out / Over-Voltage Window: VL = 1.00 V, VH = 1.40 V (vcm=1.20 V, vrise=0.20 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.2 vrise=0.2
.param vh={vcm+vrise} vl={vcm-vrise}
.param ibias=2u en=3.3 cload=0.1p rload=1G
.param fin=10k vamp=1.65 tnom=27
.param ac_vdd=0 ac_vss=0
.temp {tnom}
.option method=gear
.option savecurrents
.option filetype=ascii
.option color0=white
.option color1=black
.option hcopydevtype=svg
Vdd vdd 0 dc {vdd} ac {ac_vdd}
Vvh vh 0 dc {vh}
Cload vout 0 {cload}
Rload vout vss {rload}
Vvl vl 0 dc {vl} ac 0
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
"
place=header}
C {devices/code_shown.sym} -220 80 0 0 {name=14_post_layout_pex_verification
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 1n 5u
meas tran tplh_pex TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tphl_pex TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
meas tran tr_pex TRIG v(vout) VAL=0.33 RISE=1 TARG v(vout) VAL=2.97 RISE=1
meas tran tf_pex TRIG v(vout) VAL=2.97 FALL=1 TARG v(vout) VAL=0.33 FALL=1
set p_tr = $curplot
dc Vin 0 3.3 2m
meas dc vth_l_pex WHEN v(vout)=1.65 RISE=1
meas dc vth_h_pex WHEN v(vout)=1.65 FALL=1
let pstat_vec = -i(Vdd) * v(vdd)
meas dc pstat_pex FIND pstat_vec AT=1.20
set p_dc = $curplot
setplot $p_tr
print {$p_dc}.pstat_pex {$p_dc}.vth_l_pex {$p_dc}.vth_h_pex tplh_pex tphl_pex tr_pex tf_pex
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"14_post_layout_pex_verification\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"14_post_layout_pex_verification\"
.endc
"
place=end}
```

## 6. Result Figures

*Pending simulation. Export SVG waveforms to `figures/14_post_layout_pex_verification.svg` and raw outputs to `raw/`.*
