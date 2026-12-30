# 04_dc_cmrr_sweep

**DC Common-Mode Rejection Ratio (CMRR)**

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
| `cmrr_db` | >= 50 (Typ 60) | `85.58` `[SIMULATED]` | dB | PASS |
| `vos2 - vos1` | Minimize shift | `+0.10` (`-1.35 mV @ 2.70 V` vs `-1.45 mV @ 0.80 V`) `[SIMULATED]` | mV | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`100 µV` DC sweeps at `VL = 0.80 V` and `VL = 2.70 V`, `ΔVCM = 1.90 V`). Longer `L = 1.0 µm` input pair + `L = 2.2 µm` PMOS mirror in `S15_FINAL2` improved CMRR by `+6 dB`: `vos1 = -1.45 mV` (`vt1 = 0.79855 V`), `vos2 = -1.35 mV` (`vt2 = 2.69865 V`), `ΔVOS = +0.10 mV`, yielding **`CMRR = 85.58 dB`** (`+35.6 dB` above the `50 dB` min spec).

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
alterparam vrise=0.05
alterparam vcm=0.85
reset
save all
dc Vin 0.75 0.85 100u
meas dc vt1 WHEN v(vout)=1.65 RISE=1
let vos1 = vt1 - 0.80
set vos1_val = $&vos1
alterparam vcm=2.75
reset
save all
dc Vin 2.65 2.75 100u
meas dc vt2 WHEN v(vout)=1.65 RISE=1
let vos1 = $vos1_val
let vos2 = vt2 - 2.70
let cmrr_db = 20 * log10(abs(1.90 / (vos2 - vos1 + 1e-15)))
print vos1 vos2 cmrr_db
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) v(vl) title "04_dc_cmrr_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) v(vl) title "04_dc_cmrr_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=04_dc_cmrr_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
alterparam vrise=0.05
alterparam vcm=0.85
reset
save all
dc Vin 0.75 0.85 100u
meas dc vt1 WHEN v(vout)=1.65 RISE=1
let vos1 = vt1 - 0.80
set vos1_val = $&vos1
alterparam vcm=2.75
reset
save all
dc Vin 2.65 2.75 100u
meas dc vt2 WHEN v(vout)=1.65 RISE=1
let vos1 = $vos1_val
let vos2 = vt2 - 2.70
let cmrr_db = 20 * log10(abs(1.90 / (vos2 - vos1 + 1e-15)))
print vos1 vos2 cmrr_db
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) v(vl) title \"04_dc_cmrr_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) v(vl) title \"04_dc_cmrr_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![04_dc_cmrr_sweep](./figures/04_dc_cmrr_sweep.svg)

- **Waveform Data:** [`raw/4.raw`](./raw/4.raw)
- **Vector Plot:** [`figures/04_dc_cmrr_sweep.svg`](./figures/04_dc_cmrr_sweep.svg)
