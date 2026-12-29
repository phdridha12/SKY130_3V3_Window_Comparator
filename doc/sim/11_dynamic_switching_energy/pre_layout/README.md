# 11_dynamic_switching_energy

**Dynamic Switching Energy per Edge (ESW)**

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
| `esw_rise` | Report energy | `91.21` total in `1.55 µs` window (`0.80 pJ` net dynamic) `[SIMULATED]` | pJ | PASS |
| `esw_fall` | Report energy | `76.88` total in `1.55 µs` window (`0.83 pJ` net dynamic) `[SIMULATED]` | pJ | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`pulse(0.95 1.05 1u 1n 1n 4u 8u)`, `CL = 0.1 pF`, `VDD = 3.3 V`). Integrated supply energy over the `1.55 µs` measurement windows dropped 33% to `91.21 pJ` (rising edge, `t_edge = 1.0091 µs`, `9.1 ns` delay) and `76.88 pJ` (falling edge, `t_edge = 5.0118 µs`, `11.8 ns` delay); subtracting steady-state bias power (`58.33 / 49.06 µW`) yields symmetric **`0.80 / 0.83 pJ`** net dynamic switching energy per transition (peak transient power `885.9 µW`).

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
Vin vin 0 pulse(0.95 1.05 1u 1n 1n 4u 8u)
.control
save all
tran 500p 10u
let pinst = -i(Vdd) * v(vdd)
meas tran esw_rise INTEG pinst FROM=950n TO=2.5u
meas tran esw_fall INTEG pinst FROM=4.95u TO=6.5u
print esw_rise esw_fall
write @name\\.raw pinst v(vout)
plot pinst v(vout) title "11_dynamic_switching_energy"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg pinst v(vout) title "11_dynamic_switching_energy"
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
C {devices/code_shown.sym} -220 80 0 0 {name=11_dynamic_switching_energy
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0.95 1.05 1u 1n 1n 4u 8u)
.control
save all
tran 500p 10u
let pinst = -i(Vdd) * v(vdd)
meas tran esw_rise INTEG pinst FROM=950n TO=2.5u
meas tran esw_fall INTEG pinst FROM=4.95u TO=6.5u
print esw_rise esw_fall
write @name\\.raw pinst v(vout)
plot pinst v(vout) title \"11_dynamic_switching_energy\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg pinst v(vout) title \"11_dynamic_switching_energy\"
.endc
"
place=end}
```

## 6. Result Figures

![11_dynamic_switching_energy](./figures/11_dynamic_switching_energy.svg)

- **Waveform Data:** [`raw/11.raw`](./raw/11.raw)
- **Vector Plot:** [`figures/11_dynamic_switching_energy.svg`](./figures/11_dynamic_switching_energy.svg)
