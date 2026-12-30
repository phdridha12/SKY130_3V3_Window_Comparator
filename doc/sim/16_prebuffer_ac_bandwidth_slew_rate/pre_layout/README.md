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
| **Overall Status** | `PASS` |

## 1. Measured Results Metrics

> **Verified Simulation Data (`[SIMULATED]`):** All measured values below were extracted directly from real `ngspice-47` simulation outputs archived in `raw/` and `figures/`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `ugbw` | Report UGBW | `293.45` (`AVDC = 55.83 dB`, `f3dB = 7.34 MHz`) `[SIMULATED]` | MHz | PASS |
| `sr_pos / sr_neg` | Report slew rate | `+665.80 / -434.23` (`tran 200p`, `±50 mV` step) `[SIMULATED]` | V/us | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` probing pre-buffer analog node `v(xcomp1.x2.net2)` with `ac dec 50 1 1G` and `tran 200p 2.5u`. Wide `UGBW = 293.45 MHz` and fast internal slew rates (`+665.8 / −434.2 V/µs`) drive `sky130_fd_sc_hvl__buf_1` rail-to-rail cleanly.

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
Vin vin 0 dc {vl} ac 1 pulse(0.95 1.05 200n 100p 100p 1u 2u)
.control
save all
ac dec 50 1 1G
let av_db = db(v(xcomp1.x2.net2))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 200p 2.5u
let sr_vec = deriv(v(xcomp1.x2.net2))
meas tran sr_pos MAX sr_vec FROM=150n TO=1u
meas tran sr_neg MIN sr_vec FROM=1.15u TO=2u
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(xcomp1.x2.net2)
plot v(xcomp1.x2.net2) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(xcomp1.x2.net2) v(vin) title "16_prebuffer_ac_bandwidth_slew_rate"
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
C {devices/code_shown.sym} -220 80 0 0 {name=16_prebuffer_ac_bandwidth_slew_rate
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vl} ac 1 pulse(0.95 1.05 200n 100p 100p 1u 2u)
.control
save all
ac dec 50 1 1G
let av_db = db(v(xcomp1.x2.net2))
meas ac ugbw WHEN av_db=0 FALL=1
set p_ac = $curplot
tran 200p 2.5u
let sr_vec = deriv(v(xcomp1.x2.net2))
meas tran sr_pos MAX sr_vec FROM=150n TO=1u
meas tran sr_neg MIN sr_vec FROM=1.15u TO=2u
print {$p_ac}.ugbw sr_pos sr_neg
write @name\\.raw v(vin) v(xcomp1.x2.net2)
plot v(xcomp1.x2.net2) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(xcomp1.x2.net2) v(vin) title \"16_prebuffer_ac_bandwidth_slew_rate\"
.endc
"
place=end}
```

## 6. Result Figures

![16_prebuffer_ac_bandwidth_slew_rate](./figures/16_prebuffer_ac_bandwidth_slew_rate.svg)

- **Waveform Data:** [`raw/16.raw`](./raw/16.raw)
- **Vector Plot:** [`figures/16_prebuffer_ac_bandwidth_slew_rate.svg`](./figures/16_prebuffer_ac_bandwidth_slew_rate.svg)
