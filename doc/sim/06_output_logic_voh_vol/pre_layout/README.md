# 06_output_logic_voh_vol

**Output Logic High / Low (VOH, VOL)**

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
| `voh` | >= 3.20 (VDD - 0.1) | `3.299985` `[SIMULATED]` | V | PASS |
| `vol` | <= 0.10 | `9.84e-9` (`9.84 nV`) `[SIMULATED]` | V | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`dc Vin 0 3.3 2m`, `Rload = 1 GΩ`, `Cload = 0.1 pF`). Output swings cleanly rail-to-rail via `sky130_fd_sc_hvl__and2_1` (`VOH = 3.3000 V`, `VOL = 9.84 nV`).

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
dc Vin 0 3.3 2m
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
print voh vol
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "06_output_logic_voh_vol"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "06_output_logic_voh_vol"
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
C {devices/code_shown.sym} -220 80 0 0 {name=06_output_logic_voh_vol
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
dc Vin 0 3.3 2m
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
print voh vol
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"06_output_logic_voh_vol\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"06_output_logic_voh_vol\"
.endc
"
place=end}
```

## 6. Result Figures

![06_output_logic_voh_vol](./figures/06_output_logic_voh_vol.svg)

- **Waveform Data:** [`raw/6.raw`](./raw/6.raw)
- **Vector Plot:** [`figures/06_output_logic_voh_vol.svg`](./figures/06_output_logic_voh_vol.svg)
