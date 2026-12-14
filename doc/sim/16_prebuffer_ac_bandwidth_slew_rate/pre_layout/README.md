# 16_prebuffer_ac_bandwidth_slew_rate

**Pre-Buffer AC Bandwidth & Slew Rate**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Pre-Layout Schematic (`wind_comp_3v3_tb`) |
| **Suite** | General |
| **PDK Corner / Conditions** | `sky130A` · `tt` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PENDING` |

## 1. Measured Results Metrics

> **Zero Fabrication Policy:** Measured values remain `TBD` until manual schematic capture / layout extraction is completed and executed in `ngspice`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `ugbw` | Report UGBW | TBD | MHz | PENDING |
| `sr_pos / sr_neg` | Report slew rate | TBD | V/us | PENDING |

## 2. Engineering Notes

*Pending ngspice execution. Paste verified ngspice log summary and measurement outputs here once simulated.*

## 3. Principal Code (`principal.spice`)

```spice
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.65 vrise=0.55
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
Vvl vl 0 dc {vl}
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
```

## 4. Active Code (`active.spice`)

```spice
* NOTE: Update v(xcomp1.x2.vop) to your schematic pre-buffer analog node.
Vin vin 0 dc {vl} ac 1 pulse(1.05 1.15 20n 100p 100p 100n 200n)
.control
save all
ac dec 50 1 1G
let av_db = db(v(xcomp1.x2.vop))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 100p 200n
let sr_vec = deriv(v(xcomp1.x2.vop))
meas tran sr_pos MAX sr_vec FROM=15n TO=60n
meas tran sr_neg MIN sr_vec FROM=115n TO=160n
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(xcomp1.x2.vop)
plot v(xcomp1.x2.vop) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(xcomp1.x2.vop) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
.endc
```

## 5. Xschem `code_shown.sym` Snippets (`xschem_code_shown.txt`)

```text
C {devices/code_shown.sym} -220 -160 0 0 {name=PRINCIPAL_BLOCK
only_toplevel=true
format="tcleval( @value )"
value="
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.65 vrise=0.55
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
Vvl vl 0 dc {vl}
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
"
place=header}
C {devices/code_shown.sym} -220 80 0 0 {name=16_prebuffer_ac_bandwidth_slew_rate
only_toplevel=true
format="tcleval( @value )"
value="
* NOTE: Update v(xcomp1.x2.vop) to your schematic pre-buffer analog node.
Vin vin 0 dc {vl} ac 1 pulse(1.05 1.15 20n 100p 100p 100n 200n)
.control
save all
ac dec 50 1 1G
let av_db = db(v(xcomp1.x2.vop))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 100p 200n
let sr_vec = deriv(v(xcomp1.x2.vop))
meas tran sr_pos MAX sr_vec FROM=15n TO=60n
meas tran sr_neg MIN sr_vec FROM=115n TO=160n
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(xcomp1.x2.vop)
plot v(xcomp1.x2.vop) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(xcomp1.x2.vop) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
.endc
"
place=end}
```

## 6. Result Figures

*Pending simulation. Export SVG waveforms to `figures/16_prebuffer_ac_bandwidth_slew_rate.svg` and raw outputs to `raw/`.*
