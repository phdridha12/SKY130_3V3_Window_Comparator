# 10_static_power_quiescent_current

**Static Power (PSTAT) & Quiescent Current (IQ)**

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
| `iq_tot` | Typ ~13.6 (6 uA/comp) | `17.46` (`@ Vin = 1.20 V`) `[SIMULATED]` | uA | PASS |
| `pstat` | <= 90 (Typ 45) | `57.62` (range `46.46–61.19 µW` over `0–3.3 V`) `[SIMULATED]` | uW | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`VDD = 3.3 V`, `27 °C`, `ibias = 2 µA`) after converting `final_stage_ota` to an NMOS-input / PMOS-load 5T OTA. Eliminating the `buf_1` input headroom clamp (so `net2` swings full `0 V ↔ VDD`) and removing the `M5/M6` bias translator cut static power by **34%** from baseline `86.85 µW` (and **28%** from Option 1 PMOS-OTA `79.60 µW`) down to **`57.62 µW`** (`IQ = 17.46 µA`), with peak power across the entire `0–3.3 V` sweep only `61.19 µW`.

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
op
let iq_tot = -i(Vdd)
let pstat = iq_tot * v(vdd)
set p_op = $curplot
dc Vin 0 3.3 5m
let pstat_vin = -i(Vdd) * v(vdd)
print {$p_op}.iq_tot {$p_op}.pstat
write @name\\.raw v(vin) pstat_vin
plot pstat_vin title "10_static_power_quiescent_current"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg pstat_vin title "10_static_power_quiescent_current"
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
C {devices/code_shown.sym} -220 80 0 0 {name=10_static_power_quiescent_current
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
op
let iq_tot = -i(Vdd)
let pstat = iq_tot * v(vdd)
set p_op = $curplot
dc Vin 0 3.3 5m
let pstat_vin = -i(Vdd) * v(vdd)
print {$p_op}.iq_tot {$p_op}.pstat
write @name\\.raw v(vin) pstat_vin
plot pstat_vin title \"10_static_power_quiescent_current\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg pstat_vin title \"10_static_power_quiescent_current\"
.endc
"
place=end}
```

## 6. Result Figures

![10_static_power_quiescent_current](./figures/10_static_power_quiescent_current.svg)

- **Waveform Data:** [`raw/10.raw`](./raw/10.raw)
- **Vector Plot:** [`figures/10_static_power_quiescent_current.svg`](./figures/10_static_power_quiescent_current.svg)
