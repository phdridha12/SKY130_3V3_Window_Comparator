# 05_dc_psrr_sweep

**DC Power-Supply Rejection Ratio (PSRR)**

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
| `psrr_db` | >= 40 (Typ 50) | `63.52` `[SIMULATED]` | dB | PASS |
| `vt_max - vt_min` | Minimize VDD shift | `-0.40` (`0.99835 V @ 3.6 V` vs `0.99875 V @ 3.0 V`) `[SIMULATED]` | mV | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`100 µV` DC sweeps at `VDD = 3.0 V` and `VDD = 3.6 V`, `ΔVDD = 0.60 V`) around `VL = 1.00 V`. Threshold shifted by only `-400 µV`, giving `PSRR_DC = 63.52 dB` (`+23.5 dB` above the `40 dB` min spec and `+13.5 dB` above `50 dB` typical).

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
Vin vin 0 dc {vcm}
.control
save all
alterparam vdd=3.0
reset
save all
dc Vin 0.95 1.05 100u
meas dc vt_min WHEN v(vout)=1.50 RISE=1
set vt_min_val = $&vt_min
set p_min = $curplot
alterparam vdd=3.6
reset
save all
dc Vin 0.95 1.05 100u
meas dc vt_max WHEN v(vout)=1.80 RISE=1
let vt_min = $vt_min_val
let psrr_db = 20 * log10(abs(0.60 / (vt_max - vt_min + 1e-15)))
let vout_min = {$p_min}.vout
print vt_min vt_max psrr_db
write @name\\.raw vout_min v(vout)
plot vout_min v(vout) title "05_dc_psrr_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg vout_min v(vout) title "05_dc_psrr_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=05_dc_psrr_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
alterparam vdd=3.0
reset
save all
dc Vin 0.95 1.05 100u
meas dc vt_min WHEN v(vout)=1.50 RISE=1
set vt_min_val = $&vt_min
set p_min = $curplot
alterparam vdd=3.6
reset
save all
dc Vin 0.95 1.05 100u
meas dc vt_max WHEN v(vout)=1.80 RISE=1
let vt_min = $vt_min_val
let psrr_db = 20 * log10(abs(0.60 / (vt_max - vt_min + 1e-15)))
let vout_min = {$p_min}.vout
print vt_min vt_max psrr_db
write @name\\.raw vout_min v(vout)
plot vout_min v(vout) title \"05_dc_psrr_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg vout_min v(vout) title \"05_dc_psrr_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![05_dc_psrr_sweep](./figures/05_dc_psrr_sweep.svg)

- **Waveform Data:** [`raw/5.raw`](./raw/5.raw)
- **Vector Plot:** [`figures/05_dc_psrr_sweep.svg`](./figures/05_dc_psrr_sweep.svg)
