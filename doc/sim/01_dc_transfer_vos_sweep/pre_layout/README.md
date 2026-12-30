# 01_dc_transfer_vos_sweep

**DC Transfer, Thresholds & Offset (VOS)**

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
| `vth_l` | 1.000 +- 0.015 | `0.99850` (`-1.50 mV` VOS) `[SIMULATED]` | V | PASS |
| `vth_h` | 1.400 +- 0.015 | `1.40150` (`+1.50 mV` VOS) `[SIMULATED]` | V | PASS |
| `win_w` | 0.400 nominal | `0.40300` (`+3.00 mV` err) `[SIMULATED]` | V | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` with `S15_FINAL2` low-VOS/sub-25 ns sizing + NMOS-input / PMOS-load `final_stage_ota` (`sky130A`, `continuous/sky130.lib.spice tt`, `VDD = 3.3 V`, `27 °C`, `vcm = 1.20 V`, `vrise = 0.20 V`, `1 mV` DC sweep step). Clean rail-to-rail window transfer (`VOH = 3.299984 V`, `VOL = 9.84 nV`) with `|VOS| = 1.50 mV` (`10×` below the `±15 mV` spec).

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
dc Vin 0 3.3 1m
meas dc vth_l WHEN v(vout)=1.65 RISE=1
meas dc vth_h WHEN v(vout)=1.65 FALL=1
let win_w = vth_h - vth_l
print vth_l vth_h win_w
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) v(vh) v(vl) title "01_dc_transfer_vos_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) v(vh) v(vl) title "01_dc_transfer_vos_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=01_dc_transfer_vos_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
dc Vin 0 3.3 1m
meas dc vth_l WHEN v(vout)=1.65 RISE=1
meas dc vth_h WHEN v(vout)=1.65 FALL=1
let win_w = vth_h - vth_l
print vth_l vth_h win_w
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) v(vh) v(vl) title \"01_dc_transfer_vos_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) v(vh) v(vl) title \"01_dc_transfer_vos_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![01_dc_transfer_vos_sweep](./figures/01_dc_transfer_vos_sweep.svg)

- **Waveform Data:** [`raw/1.raw`](./raw/1.raw)
- **Vector Plot:** [`figures/01_dc_transfer_vos_sweep.svg`](./figures/01_dc_transfer_vos_sweep.svg)
