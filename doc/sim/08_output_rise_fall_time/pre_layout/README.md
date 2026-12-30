# 08_output_rise_fall_time

**Output Rise / Fall Time (tR, tF, 10-90%)**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Pre-Layout Schematic (`wind_comp_3v3_tb`) |
| **Suite** | Proposal |
| **PDK Corner / Conditions** | `sky130A` · `tt` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PASS` |

## 1. Measured Results Metrics

> **Verified Simulation Data (`[SIMULATED]`):** All measured values below were extracted directly from real `ngspice-47` simulation outputs archived in `raw/` and `figures/`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `trise (10-90%)` | <= 4.0 (Typ 2.0) | `1.680` `[SIMULATED]` | ns | PASS |
| `tfall (90-10%)` | <= 4.0 (Typ 2.0) | `1.379` `[SIMULATED]` | ns | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`10%–90%` between `0.33 V` and `2.97 V`, `CL = 0.1 pF`). Both `tR = 1.68 ns` and `tF = 1.38 ns` beat both the `2.0 ns` typical target and `4.0 ns` max spec.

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
tran 500p 5u
meas tran trise TRIG v(vout) VAL=0.33 RISE=1 TARG v(vout) VAL=2.97 RISE=1
meas tran tfall TRIG v(vout) VAL=2.97 FALL=1 TARG v(vout) VAL=0.33 FALL=1
print trise tfall
write @name\\.raw v(vout)
plot v(vout) title "08_output_rise_fall_time"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vout) title "08_output_rise_fall_time"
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
C {devices/code_shown.sym} -220 80 0 0 {name=08_output_rise_fall_time
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 500p 5u
meas tran trise TRIG v(vout) VAL=0.33 RISE=1 TARG v(vout) VAL=2.97 RISE=1
meas tran tfall TRIG v(vout) VAL=2.97 FALL=1 TARG v(vout) VAL=0.33 FALL=1
print trise tfall
write @name\\.raw v(vout)
plot v(vout) title \"08_output_rise_fall_time\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vout) title \"08_output_rise_fall_time\"
.endc
"
place=end}
```

## 6. Result Figures

![08_output_rise_fall_time](./figures/08_output_rise_fall_time.svg)

- **Waveform Data:** [`raw/8.raw`](./raw/8.raw)
- **Vector Plot:** [`figures/08_output_rise_fall_time.svg`](./figures/08_output_rise_fall_time.svg)
