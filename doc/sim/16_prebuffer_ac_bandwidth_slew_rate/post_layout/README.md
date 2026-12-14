# 16_prebuffer_ac_bandwidth_slew_rate

**Pre-Buffer AC Bandwidth & Slew Rate**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Post-Layout PEX (`wind_comp_3v3_pex_tb`) |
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
* NOTE: Update v(x1.prebuf_node) to your extracted PEX pre-buffer analog node.
Vin vin 0 dc {vl} ac 1 pulse(1.05 1.15 1u 1n 1n 5u 10u)
.control
save all
ac dec 50 1 1G
let av_db = db(v(x1.prebuf_node))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 1n 10u
let sr_vec = deriv(v(x1.prebuf_node))
meas tran sr_pos MAX sr_vec FROM=0.9u TO=4u
meas tran sr_neg MIN sr_vec FROM=5.9u TO=9u
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(x1.prebuf_node)
plot v(x1.prebuf_node) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(x1.prebuf_node) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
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
* NOTE: Update v(x1.prebuf_node) to your extracted PEX pre-buffer analog node.
Vin vin 0 dc {vl} ac 1 pulse(1.05 1.15 1u 1n 1n 5u 10u)
.control
save all
ac dec 50 1 1G
let av_db = db(v(x1.prebuf_node))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 1n 10u
let sr_vec = deriv(v(x1.prebuf_node))
meas tran sr_pos MAX sr_vec FROM=0.9u TO=4u
meas tran sr_neg MIN sr_vec FROM=5.9u TO=9u
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(x1.prebuf_node)
plot v(x1.prebuf_node) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(x1.prebuf_node) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
.endc
"
place=end}
```

## 6. Result Figures

*Pending simulation. Export SVG waveforms to `figures/16_prebuffer_ac_bandwidth_slew_rate.svg` and raw outputs to `raw/`.*
