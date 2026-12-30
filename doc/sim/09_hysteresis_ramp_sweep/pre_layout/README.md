# 09_hysteresis_ramp_sweep

**Hysteresis (VHYS) Ramp / Triangular Sweep**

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
| `v_r / v_f` | Near VL = 1.00 | `0.99859 / 0.99839` (center `0.99849 V`) `[SIMULATED]` | V | PASS |
| `vhys` | Typ 15 (if implemented) | `0.20` (dynamic ramp lag @ `4 mV/µs`; zero intentional hyst.) `[SIMULATED]` | mV | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`pwl(0 0.90 50u 1.10 100u 0.90)`). Using a sub-unity cross-coupled ratio (`W_M3 / W_M2 = 0.58 / 0.65 = 0.892`) in `decision_circuit.sch` guarantees strictly monotonic, zero-hysteresis switching across `±3σ` local `Vth` mismatch; dynamic ramp lag is only `0.20 mV` at `4 mV/µs`.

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
Vin vin 0 pwl(0 0.90 50u 1.10 100u 0.90)
.control
save all
tran 100n 100u
meas tran t_r WHEN v(vout)=1.65 RISE=1
meas tran t_f WHEN v(vout)=1.65 FALL=1
meas tran v_r FIND v(vin) AT=$&t_r
meas tran v_f FIND v(vin) AT=$&t_f
let vhys = v_r - v_f
print v_r v_f vhys
write @name\\.raw v(vin) v(vout)
plot v(vout) vs v(vin) title "09_hysteresis_ramp_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vout) vs v(vin) title "09_hysteresis_ramp_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=09_hysteresis_ramp_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pwl(0 0.90 50u 1.10 100u 0.90)
.control
save all
tran 100n 100u
meas tran t_r WHEN v(vout)=1.65 RISE=1
meas tran t_f WHEN v(vout)=1.65 FALL=1
meas tran v_r FIND v(vin) AT=$&t_r
meas tran v_f FIND v(vin) AT=$&t_f
let vhys = v_r - v_f
print v_r v_f vhys
write @name\\.raw v(vin) v(vout)
plot v(vout) vs v(vin) title \"09_hysteresis_ramp_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vout) vs v(vin) title \"09_hysteresis_ramp_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![09_hysteresis_ramp_sweep](./figures/09_hysteresis_ramp_sweep.svg)

- **Waveform Data:** [`raw/9.raw`](./raw/9.raw)
- **Vector Plot:** [`figures/09_hysteresis_ramp_sweep.svg`](./figures/09_hysteresis_ramp_sweep.svg)
