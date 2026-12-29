# 07_propagation_delay_overdrive

**Propagation Delay (tPLH, tPHL) at +/-10 mV Overdrive**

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
| `tplh` | <= 25 (Typ 12) | `13.44` `[SIMULATED]` | ns | PASS |
| `tphl` | <= 25 (Typ 12) | `17.96` `[SIMULATED]` | ns | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` at `±10 mV` overdrive (`0.99 V ↔ 1.01 V`, `ibias = 2 µA`, `CL = 0.1 pF`) with Option 1 sizing + NMOS-input / PMOS-load `final_stage_ota` (`M1,M3 W=0.8/L=0.5 m=2`; `M2,M4 W=1.0/L=0.5 m=2`; `M5 W=0.42/L=1.5 m=6`). Propagation delay dropped **17.7× / 13.6×** from original baseline `237.3 / 244.7 ns` down to **`tPLH = 13.44 ns` / `tPHL = 17.96 ns`** (and stays `≤ 20.7 ns` across `TT`, `SS/-40°C/3.0V`, `FF/125°C/3.6V`, and `SF/125°C/3.6V`). At `±50 mV` overdrive (Suite 11), switching delay drops to `9.1–11.8 ns`.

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
tran 1n 5u
meas tran tplh TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tphl TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
print tplh tphl
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "07_propagation_delay_overdrive"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "07_propagation_delay_overdrive"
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
C {devices/code_shown.sym} -220 80 0 0 {name=07_propagation_delay_overdrive
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 1n 5u
meas tran tplh TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tphl TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
print tplh tphl
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"07_propagation_delay_overdrive\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"07_propagation_delay_overdrive\"
.endc
"
place=end}
```

## 6. Result Figures

![07_propagation_delay_overdrive](./figures/07_propagation_delay_overdrive.svg)

- **Waveform Data:** [`raw/7.raw`](./raw/7.raw)
- **Vector Plot:** [`figures/07_propagation_delay_overdrive.svg`](./figures/07_propagation_delay_overdrive.svg)
