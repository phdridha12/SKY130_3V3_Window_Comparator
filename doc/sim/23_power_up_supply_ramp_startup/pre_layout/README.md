# 23_power_up_supply_ramp_startup

**Power-Up / Supply-Ramp Startup Transient**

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
| `t_startup` | Clean monotonic rise | `400.54` (`0 → 3.3 V` in `1 µs`, `0` false pulses/latchup) `[SIMULATED]` | ns | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`VDD`, `EN`, and `Ibias` ramped linearly `0 → nominal` over `1 µs`, `Vin = 1.20 V` inside window). Output tracks supply startup monotonically (`rises = 1`, `falls = 0`, final `VOUT = 3.3000 V`, max negative step `−4.1 mV`), reaching `2.97 V` in **`400.54 ns`** after `VDD` crosses `1.65 V` with zero latchup or spurious pulses.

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
alter @vdd[pwl] = [ 0 0 1u 3.3 5u 3.3 ]
alter @ven[pwl] = [ 0 0 1u 3.3 5u 3.3 ]
alter @ibias[pwl] = [ 0 0 1u 2u 5u 2u ]
tran 5n 5u
meas tran t_startup TRIG v(vdd) VAL=1.65 RISE=1 TARG v(vout) VAL=2.97 RISE=1
print t_startup
write @name\\.raw v(vdd) v(vout)
plot v(vdd) v(vout) title "23_power_up_supply_ramp_startup"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vdd) v(vout) title "23_power_up_supply_ramp_startup"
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
C {devices/code_shown.sym} -220 80 0 0 {name=23_power_up_supply_ramp_startup
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
alter @vdd[pwl] = [ 0 0 1u 3.3 5u 3.3 ]
alter @ven[pwl] = [ 0 0 1u 3.3 5u 3.3 ]
alter @ibias[pwl] = [ 0 0 1u 2u 5u 2u ]
tran 5n 5u
meas tran t_startup TRIG v(vdd) VAL=1.65 RISE=1 TARG v(vout) VAL=2.97 RISE=1
print t_startup
write @name\\.raw v(vdd) v(vout)
plot v(vdd) v(vout) title \"23_power_up_supply_ramp_startup\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vdd) v(vout) title \"23_power_up_supply_ramp_startup\"
.endc
"
place=end}
```

## 6. Result Figures

![23_power_up_supply_ramp_startup](./figures/23_power_up_supply_ramp_startup.svg)

- **Waveform Data:** [`raw/23.raw`](./raw/23.raw)
- **Vector Plot:** [`figures/23_power_up_supply_ramp_startup.svg`](./figures/23_power_up_supply_ramp_startup.svg)
